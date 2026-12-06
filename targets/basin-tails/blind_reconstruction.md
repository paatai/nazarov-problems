# Blind reconstruction (level 1) — target `basin-tails` (P037-Q4)

Role: blind reconstructor, **level 1** (only the hypotheses and the claimed conclusions were given).
Before Phase 1 was saved, the only sources read were `targets/ROLES.md`, the verified paper `paper/gef-basins/main.tex`
(cited below as [GB]) and the NSV source `data/src/P037/` (cited as [NSV]). No file of `targets/basin-tails/` other than this
one was opened before Phase 1 was saved. Scratch numerics: `/tmp/bt_check/` (not part of any proof).

---------------------------------------------------------------------------------------------------------------------------

# PHASE 1 — independent reconstruction

## 0. Conventions and the results used

* $f(z)=\sum_k\xi_kz^k/\sqrt{k!}$ (GEF), $U=\log|f|-\frac12|z|^2$, gradient curves = integral curves of $\dot Z=-\nabla U(Z)$,
  basins $B(a)$, neighbours, $N(a)$ = number of basins neighbouring $B(a)$, all as in [GB, §1–2].
* **Convention (that of [GB]).** $a_0$ = sink of the basin containing the origin (a.s. well defined), $N_0=N(a_0)$.
  By [GB, Prop. `prop:palm`] and [GB, Lemma `lem:Nmeas`], $\mathbb P(N_0\ge N)=\mathbb P^0_{\mathcal Z}(N\ge N)$, the Palm
  probability at a typical zero; so every bound below holds verbatim in the Palm convention. The "zero closest to $0$"
  convention is addressed in Remarks 1.8 and 2.5.
* From [GB] (verified paper) we use: Lemma `lem:flow` (monotonicity of $U$, $\omega$-limits), Lemma `lem:sink`,
  Lemma `lem:trap` (trapping by Jordan curves of segments and circular arcs, corners allowed), Lemma `lem:zerodisk`,
  the set $\mathcal P_0$ (full measure; contains a Borel set $\mathcal P_0'$ of full measure) and the identity
  [GB, eq. `eq:Nincidence`] of Lemma `lem:NS`: for $f\in\mathcal P_0$ and every zero $a$,
  $N(a)=\#\{b\in\mathcal Z_f\setminus\{a\}:\ n(s,a)\,n(s,b)\ge1\text{ for some saddle }s\}$.
  We re-prove a coordinate version of [GB, Lemma `lem:box`] (Lemma B below).
* From [NSV] (GAFA 2007): Theorem 1.2 (partition) and Theorem 1.4 (long gradient curve), quoted exactly in §2.1, and the
  translation covariance [NSV, Lemmas 2.4–2.6].

Elementary facts used repeatedly: for a standard complex Gaussian $\xi$ (density $\pi^{-1}e^{-|w|^2}$),
$\mathbb P(|\xi|\le\delta)=1-e^{-\delta^2}$ and $\mathbb P(|\xi-a|\le\delta)\ge\delta^2e^{-(|a|+\delta)^2}$.

---------------------------------------------------------------------------------------------------------------------------

## 1. Claim (L): lower bound

**Theorem L.** For every $N\ge100$,
$$\mathbb P(N_0\ge N)\ \ge\ \exp\bigl(-\tfrac12N^2\log N-4N^2\bigr).$$
Consequently $\mathbb P(N_0\ge N)\ge\exp(-CN^2\log N)$ for all $N\ge2$, with $C=22735$.
**Status: [proved]** (both the general form and the explicit form for $N\ge100$; proof in 1.1–1.7).

### 1.1 The model, the perturbation class, coordinates

Fix $N\ge100$ and put
$$\varepsilon=\tfrac12,\qquad \kappa=\frac1{\sqrt{(N+1)!}},\qquad g(z)=\kappa\,(z^{N+1}-\varepsilon^Nz),\qquad p(\zeta)=\zeta^{N+1}-\zeta=\zeta(\zeta^N-1),\qquad \eta=N^{-2}.$$
$g$ has the simple zeros $0$ and $\varepsilon\omega^j$, $\omega=e^{2\pi i/N}$. For an entire $f$ define $e(\zeta)$ by
$f(\varepsilon\zeta)=\kappa\varepsilon^{N+1}\,(p(\zeta)+e(\zeta))$, and let
$$\mathcal F_N=\Bigl\{f:\ |e(\zeta)|\le\eta\ \text{for }|\zeta|\le1+\tfrac3N\Bigr\}=\Bigl\{f:\ \sup_{|z|\le\varepsilon(1+3/N)}|f-g|\le\eta\,\kappa\varepsilon^{N+1}\Bigr\}.$$

*Scaling.* $U_f(\varepsilon\zeta)=\log(\kappa\varepsilon^{N+1})+V_e(\zeta)$ with $V_e=\log|p+e|-\frac{\varepsilon^2}2|\zeta|^2$. The similarity
$z=\varepsilon\zeta$ maps gradient curves, critical points (with type), zeros, separatrices and basins of $U_f$ to those of
$V_e$ (time is rescaled by $\varepsilon^2$). In particular, at $z=\varepsilon\zeta$:
$|f'(z)|>|z||f(z)|\iff|(p+e)'(\zeta)|>\varepsilon^2|\zeta||(p+e)(\zeta)|$, and
$\langle\nabla U_f(z),z-z_0\rangle=\langle\nabla V_e(\zeta),\zeta-\zeta_0\rangle$. Since $\nabla V_e=\overline{(p+e)'/(p+e)}-\varepsilon^2\zeta$,
the inequality $|(p+e)'|>\varepsilon^2|\zeta||p+e|$ at a point where $p+e\neq0$ excludes a critical point there.

*Cauchy bounds.* For $|\zeta|\le1+2/N$ (circles of radius $1/N$): $|e|\le\eta$, $|e'|\le N\eta$, $|e''|\le2N^2\eta$.

*Logarithmic coordinates.* On the sector $|\arg\zeta|<\pi/N$ put $w=N\log\zeta=u+iv$ ($\zeta=e^{w/N}$), and
$$x=e^u=|\zeta|^N,\qquad y=Nx,\qquad t=\log y=u+\log N,\qquad \widetilde V_e(w)=V_e(e^{w/N}),\qquad W=N\widetilde V_e .$$
The map $w\mapsto e^{w/N}$ is conformal, so the gradient curves of $\widetilde V_e$ (or $W$) in the $w$-plane, or in the
$(t,v)$-plane (a translate), are the gradient curves of $V_e$, reparametrised with positive speed; critical points
correspond with their type and nondegeneracy (the Hessian at a critical point transforms by congruence). Lemma `lem:trap`
can therefore be applied to $-\nabla_w\widetilde V_e$ in the $w$-plane. For $e=0$ (write $\widetilde V$):
$$\widetilde V(w)=\log|e^w-1|+\frac uN-\frac{\varepsilon^2}2e^{2u/N},\qquad
\partial_u\widetilde V=\frac1N-\frac{\varepsilon^2}Ne^{2u/N}-\frac{x(\cos v-x)}{D},\qquad \partial_v\widetilde V=\frac{x\sin v}{D},$$
$D=|e^w-1|^2=1-2x\cos v+x^2$. Where $p\ne0$: $\widetilde V_e=\widetilde V+\log|1+E|$ with $E(w)=e(\zeta)/p(\zeta)$,
$\nabla_w\log|1+E|=\overline{E'/(1+E)}$, $E'(w)=\frac\zeta N(e/p)'(\zeta)$,
$E''(w)=\bigl(\frac\zeta N\bigr)^2(e/p)''(\zeta)+\frac{\zeta}{N^2}(e/p)'(\zeta)$. Derivatives: $\partial_t=\partial_u$,
$\partial_\theta=N\partial_v$ ($\theta=\arg\zeta$), $\partial_r=\frac Nr\partial_u$ ($r=|\zeta|$).

*Sets* ($\beta=\pi/4$):
* $D_0=\{|\zeta|\le r_0\}$, $r_0^N=\frac1{8N}$ (the line $y=\frac18$); for $N\ge100$, $r_0=(8N)^{-1/N}\ge0.935$.
* $S_{\rm in}=\{\frac18\le y\le\frac14,\ |v|\le\beta\}$ and the box $Q=\{\frac14\le y\le2,\ |v|\le\beta\}$ (rectangles in $(t,v)$).
* $S_{\rm out}=\{\log\frac2N\le u\le0,\ |v|\le\beta\}$, $D_1=\{|w|\le1\}$, $O_L=S_{\rm out}\setminus\operatorname{int}D_1$, and $\Xi_1=e^{D_1/N}$ (the image in the $\zeta$-plane).
* $T_{\rm in}=D_0\cup S_{\rm in}$ (in the $\zeta$-plane: $D_0$ union the polar rectangle $r_0\le r\le r_1$, $|\theta|\le\beta/N$, $r_1^N=\frac1{4N}$), and $T_{\rm out}=S_{\rm out}\cup D_1$ (in the $w$-plane).

A set given in the $(t,v)$- or $w$-plane is identified with its image in the $\zeta$-plane under $\zeta=e^{w/N}$, and $\varepsilon A$,
$\omega^j\varepsilon A$ denote its images in the $z$-plane.

On $Q\cup S_{\rm in}$: $x\le2/N$, $r_0\le|\zeta|\le1$. On $O_L$: $|v|\le\beta<1$ and $|w|\ge1$ force $u\le-\sqrt{1-\beta^2}=-0.619$,
so $2/N\le x\le e^{-0.619}=0.5386$ and $|\zeta|\ge(2/N)^{1/N}\ge0.96$.

### 1.2 Lemma B (box lemma in adapted coordinates)

**Lemma B.** Let $Q=[t_1,t_2]\times[v_1,v_2]$ and let $W$ be $C^2$ near $Q$ and an increasing affine function of $U$ composed
with a conformal chart (as above). Assume on $Q$: $W_{tt}<0$, $W_{vv}>0$; on the closed sides: $W_t>0$ on the left side,
$W_t<0$ on the right side, $W_v>0$ on the top side, $W_v<0$ on the bottom side. Then $W$ has exactly one critical point $s$ in
$Q$; it is interior and a nondegenerate saddle; one descending separatrix of $s$ leaves $Q$ through the open left side, the
other through the open right side, and each stays in $Q$ before leaving.

*Proof* (the proof of [GB, Lemma `lem:box`] with $(x,y,U)\to(t,v,W)$). $\det\operatorname{Hess}W=W_{tt}W_{vv}-W_{tv}^2<0$ on $Q$,
so every critical point in $Q$ is a nondegenerate saddle of index $-1$. On each side the named component of $\nabla W$ has the
strict sign of the same component of $A(t,v)=(t_c-t,\,v-v_c)$ ($(t_c,v_c)$ the centre), so the linear homotopy has no zero on
$\partial Q$ and $\deg(\nabla W,Q,0)=\deg(A,Q,0)=-1$: exactly one critical point $s=(t_s,v_s)$, interior. As $W_{vv}>0$ and
$W_v(s)=0$, $W(t_s,v)>W(s)$ for $v\ne v_s$. An eigenvector $\nu$ of $\operatorname{Hess}W(s)$ for its negative eigenvalue has
$\nu_t\ne0$ (else its Rayleigh quotient would be $W_{vv}(s)>0$). The descending separatrix $\gamma$ tangent to $\nu$ with
$\nu_t>0$ has $W<W(s)$, so it never meets the vertical segment through $s$ while in $Q$, hence $t>t_s$ on it while in $Q$. It
cannot stay in $Q$ forever (it would converge to a critical point in $Q$, i.e. to $s$, while $W$ decreases from values below
$W(s)$; [GB, Lemma `lem:flow`]). On the closed top and bottom sides $-\nabla W$ points strictly into $Q$, so $\gamma$ cannot exit
there, and it exits through the open right side. Symmetrically for the other separatrix and the left side. $\square$

### 1.3 Proposition L1 (robust configuration)

**Proposition L1.** Let $N\ge100$ and $f\in\mathcal F_N$. Then
1. $f$ has exactly one zero $a_c$ in $\varepsilon D_0$; it is simple, $\varepsilon D_0\subset B(a_c)$ (so $a_0=a_c$), $U_f$ has no
   critical point in $\varepsilon D_0$, and $a_c$ is the zero of $f$ closest to $0$;
2. for each $j\in\{0,\dots,N-1\}$, $U_f$ has a nondegenerate saddle $s_j$ in $\omega^j\varepsilon Q$ whose two descending
   separatrices terminate at $a_c$ and at the unique zero $b_j$ of $f$ in $\omega^j\varepsilon\Xi_1$; the zeros
   $b_0,\dots,b_{N-1}$ are pairwise distinct and different from $a_c$.

**Step 0 (reduction to $j=0$).** For $f\in\mathcal F_N$ put $f_j(z)=\omega^{-j}f(\omega^jz)$. Since $g(\omega^jz)=\omega^jg(z)$,
$|f_j(z)-g(z)|=|f(\omega^jz)-g(\omega^jz)|$, so $f_j\in\mathcal F_N$; and $U_{f_j}(z)=U_f(\omega^jz)$. The rotation
$z\mapsto\omega^jz$ (an isometry) maps the zeros, saddles and gradient curves of $U_{f_j}$ to those of $U_f$, and maps $\varepsilon D_0$
onto itself. Hence it suffices to prove item 2 for $j=0$ (for every $f\in\mathcal F_N$). Distinctness: $|v|\le|w|\le1$ on
$D_1$, so $\Xi_1\subset\{|\arg\zeta|\le1/N\}$, and the rotated copies lie in the disjoint sectors $|\arg\zeta-2\pi j/N|\le1/N$
($2\pi/N>2/N$); also $\Xi_1\cap D_0=\emptyset$.

**Step 1 (expansion near the saddle).** On $\Omega=\{\frac18\le y\le2,\ |v|\le\beta\}=Q\cup S_{\rm in}$ we have $x\le2/N<1$, and
$N\log|1-e^w|=-\sum_{m\ge1}y^m\cos(mv)/(mN^{m-1})$, $u=t-\log N$, $e^{2u/N}=N^{-2/N}e^{2t/N}$. Hence
$$W=\text{const}+\Phi_N+\Psi_1+\Psi_2+\Psi_3,\qquad \Phi_N(t,v)=(1-\varepsilon_N^2)\,t-e^t\cos v,\qquad \varepsilon_N^2=\varepsilon^2N^{-2/N},$$
$\Psi_1=-\sum_{m\ge2}\frac{y^m\cos(mv)}{mN^{m-1}}$, $\Psi_2=-\frac{N\varepsilon^2}2N^{-2/N}\bigl(e^{2t/N}-1-\frac{2t}N\bigr)$,
$\Psi_3=N\log|1+E|$. For $N\ge100$ ($q=y/N\le0.02$, $|t|\le\log8$), every first-order partial derivative of
$\Psi=\Psi_1+\Psi_2+\Psi_3$ is at most $6.4/N$ and every second-order one at most $11.3/N$ in absolute value on $\Omega$:
* $|\partial\Psi_1|\le\sum_{m\ge2}y^m/N^{m-1}=Nq^2/(1-q)\le4.09/N$; $|\partial^2\Psi_1|\le\sum_{m\ge2}my^m/N^{m-1}\le2Nq^2/(1-q)^2\le8.34/N$.
* $|\Psi_2'|\le\varepsilon^2|e^{2t/N}-1|\le\varepsilon^2\frac{2|t|}Ne^{2|t|/N}\le1.1/N$; $|\Psi_2''|\le2\varepsilon^2e^{2|t|/N}/N\le0.53/N$.
* $\Psi_3=\operatorname{Re}F$, $F=N\log(1+E)$, so $|\partial\Psi_3|\le|F'|$, $|\partial^2\Psi_3|\le|F''|$. On $\Omega$:
  $|p|\ge|\zeta|(1-x)\ge0.916$, $|p'|=|(N+1)\zeta^N-1|\le3.02$, $|p''|=N(N+1)|\zeta|^{N-1}\le2.14(N+1)$; hence
  $|E|\le1.1\eta$, $|(e/p)'|\le1.13N\eta$, $|(e/p)''|\le2.31N^2\eta$, $|E'|\le1.13\eta$, $|E''|\le2.33\eta$, and
  $|F'|\le N|E'|/(1-|E|)\le1.14/N$, $|F''|\le N\bigl(|E''|(1+|E|)+|E'|^2\bigr)/(1-|E|)^2\le2.35/N$ (using $\eta=N^{-2}$).

**Step 2 (the box).** $\partial_t\Phi_N=1-\varepsilon_N^2-y\cos v$, $\partial_v\Phi_N=y\sin v$, $\partial_{tt}\Phi_N=-y\cos v$,
$\partial_{vv}\Phi_N=y\cos v$, and $1-\varepsilon_N^2\in[0.75,\,0.75+\frac{\log N}{2N}]\subset[0.75,0.774]$. On $Q$
($\frac14\le y\le2$, $|v|\le\frac\pi4$): $\partial_{tt}\Phi_N\le-0.1767$, $\partial_{vv}\Phi_N\ge0.1767$; on the left side
($y=\frac14$) $\partial_t\Phi_N\ge0.5$; on the right side ($y=2$) $\partial_t\Phi_N\le0.774-\sqrt2\le-0.640$; on the top/bottom
$\pm\partial_v\Phi_N\ge0.1767$. With Step 1 ($6.4/N\le0.064$, $11.3/N\le0.113$) all hypotheses of Lemma B hold for $W$.
Also $f\ne0$ on $\varepsilon Q$ ($|p|\ge0.916>\eta$). So $U_f$ has exactly one critical point $s_0$ in $\varepsilon Q$, a
nondegenerate saddle, with descending separatrices $\delta_L$, $\delta_R$ leaving through the open left side $\{y=\frac14\}$
and the open right side $\{y=2\}$. (Numerical cross-check for $e=0$, `/tmp/bt_check/check1.py`: the five margins are
$-0.181,\ 0.177,\ 0.528,\ -0.645,\ 0.177$ at $N=100$.)

**Step 3 (inner trap; $\delta_L\to a_c$).**
*(a) The central zero disk $\varepsilon D_0$.* On $|\zeta|=r_0$: $|p|\ge r_0(1-\frac1{8N})\ge0.93>\eta\ge|e|$, so by Rouché $p+e$ has
exactly one zero in $D_0$ (as $p$ does: $\zeta=0$), none on $\partial D_0$. For $|\zeta|\le r_0$:
$|(p+e)'|\ge1-\frac{N+1}{8N}-N\eta\ge0.863>0.2504\ge\varepsilon^2r_0\bigl(r_0(1+\frac1{8N})+\eta\bigr)\ge\varepsilon^2|\zeta||p+e|$.
On $|\zeta|=r_0$: $\langle\nabla V,\zeta\rangle=\operatorname{Re}\frac{\zeta p'}{p}-\varepsilon^2|\zeta|^2
=\operatorname{Re}\bigl(1+\frac{N\zeta^N}{\zeta^N-1}\bigr)-\varepsilon^2r_0^2\ge1-\frac{1/8}{1-1/(8N)}-\frac14\ge0.624$, and
$|\langle\nabla V_e-\nabla V,\zeta\rangle|=\bigl|\operatorname{Re}\frac{\zeta(e/p)'}{1+e/p}\bigr|\le\frac{|(e/p)'|}{1-|e/p|}\le0.011$
(using $|p|\ge0.93$, $|p'|\le1.13$, $|e'|\le N\eta$). By [GB, Lemma `lem:zerodisk`] (centre $0$), the zero $a_c$ of $f$ in
$\varepsilon D_0$ is simple, $U_f$ has no critical point in $\varepsilon D_0$, and $\varepsilon D_0\subset B(a_c)$; as $0\in\varepsilon D_0$, $a_0=a_c$.
*(b) The strip $S_{\rm in}$.* For $\frac18\le y\le\frac14$: $\partial_tW\ge\partial_t\Phi_N-0.064\ge0.5-0.064>0$; on $v=\pm\beta$:
$\pm\partial_vW\ge\frac18\sin\beta-0.064\ge0.024>0$; and $f\ne0$ there ($|p|\ge0.916$).
*(c) Trapping.* In the $\zeta$-plane $\partial T_{\rm in}$ is the Jordan curve formed by the long arc $\{|\zeta|=r_0,\ |\theta|\ge\beta/N\}$, the
radial segments $\{\theta=\pm\beta/N,\ r_0\le r\le r_1\}$ and the short arc $\{r=r_1,\ |\theta|\le\beta/N\}$ (the left side of $Q$). For
$Y=-\nabla V_e$ and the inward normals: on the long arc $\langle Y,-\zeta/r_0\rangle=\langle\nabla V_e,\zeta\rangle/r_0>0$ by (a); on
$\theta=\pm\beta/N$, $\langle Y,\mp e_\theta\rangle=\pm\frac1r\partial_\theta V_e=\pm\frac1r\partial_vW>0$ by (b); on the short arc
$\langle Y,-e_r\rangle=\partial_rV_e=\frac1r\partial_tW>0$ by Lemma B's hypothesis on the closed left side. All pieces are closed, so the
corners are covered. By [GB, Lemma `lem:trap`] (scaled by $\varepsilon$), no gradient curve leaves $\varepsilon T_{\rm in}$.
*(d) Conclusion.* $\varepsilon T_{\rm in}$ is compact, contains no critical point (by (a) and $\partial_tW\ne0$ on $S_{\rm in}$) and exactly
one zero, $a_c$. The separatrix $\delta_L$ crosses the open short arc, so it stays in $\varepsilon T_{\rm in}$ afterwards. If
$\liminf|\delta_L-a_c|>0$, it would eventually stay in the compact set $\varepsilon T_{\rm in}\setminus D(a_c,\delta')\subset\mathbb C\setminus\mathcal Z_f$,
and by [GB, Lemma `lem:flow`(b)] its $\omega$-limit set would be a nonempty set of critical points there, which is impossible. Hence
$\liminf|\delta_L-a_c|=0$, and $\delta_L$ terminates at $a_c$ by [GB, Lemma `lem:sink`].

**Step 4 (outer trap; $\delta_R\to b_0$).** We work in the $w$-plane (the chart is injective on $|v|<\pi$, and $T_{\rm out}\subset\{|v|\le1\}$).
*(a) The ring zero.* On $|w|=1$: $|e^w-1|\ge|w|\bigl(1-\sum_{n\ge1}\frac{|w|^n}{(n+1)!}\bigr)=3-e\ge0.2817$, so
$|p(e^{w/N})|=e^{u/N}|e^w-1|\ge0.278>\eta$. Rouché in the variable $w$ ($|\zeta|\le e^{1/N}\le1+\frac2N$, so the Cauchy bounds
apply): $p+e$ has exactly one zero in $\Xi_1$, as $p(e^{w/N})=e^{w/N}(e^w-1)$ has only $w=0$ in $|w|\le1$. Call $b_0$ the corresponding
zero of $f$; it is simple. On $\Xi_1$: $|(p+e)'|\ge(N+1)e^{-1}-1-N\eta\ge36>0.44\ge\varepsilon^2e^{1/N}\bigl(e^{1/N}(e-1)+\eta\bigr)\ge\varepsilon^2|\zeta||p+e|$,
so there is no critical point in $\Xi_1$.
*(b) Inflow through $|w|=1$.* With $k(w)=\log\frac{e^w-1}w$: $\langle\nabla\widetilde V,w\rangle=1+\operatorname{Re}(wk'(w))+\frac uN\bigl(1-\varepsilon^2e^{2u/N}\bigr)$,
and $wk'(w)=\frac w{1-e^{-w}}-1=\frac w2+\sum_{j\ge1}\frac{B_{2j}}{(2j)!}w^{2j}$, so $|wk'(w)|\le\frac12+\frac1{12}+\frac1{720}+\frac1{30240}+\dots\le0.585$
on $|w|=1$, giving $\langle\nabla\widetilde V,w\rangle\ge1-0.585-\frac1N\ge0.40$. The perturbation:
$|\langle\nabla\log|1+E|,w\rangle|\le|E'|/(1-|E|)\le40\eta\cdot1.001\le0.005$ (on $|w|=1$: $|p|\ge0.278$, $|p'|\le(N+1)e+1\le2.76N$, hence
$|(e/p)'|\le39.3N\eta$, $|E'|\le e^{1/N}\cdot39.3\eta\le40\eta$, $|E|\le3.6\eta$). So $\langle\nabla\widetilde V_e,w\rangle>0$ on $|w|=1$.
*(c) The corridor $O_L$.* There $2/N\le x\le0.5386$ and $0.96\le|\zeta|\le1$, so $|p|\ge|\zeta|(1-x)\ge0.44>\eta$ (no zero), and
$|(p+e)'|\ge(N+1)x-1-N\eta\ge1+\frac1N>0.39\ge\varepsilon^2|\zeta|\bigl(|\zeta|(1+x)+\eta\bigr)\ge\varepsilon^2|\zeta||p+e|$ (no critical point). On the
segments $v=\pm\beta$, $\log\frac2N\le u\le-\sqrt{1-\beta^2}$: $\pm\partial_v\widetilde V=\frac{x\sin\beta}{D}\ge\frac{x\sin\beta}{1+x^2}\ge\frac{1.41}N$, while
$|\partial_v\log|1+E||\le|E'|/(1-|E|)\le2.7\eta$ (there $|e^w-1|\ge\sin\beta$, so $|p|\ge0.678$; $|p'|\le0.554N$). So $\pm\partial_v\widetilde V_e>0$.
*(d) Trapping.* $\partial T_{\rm out}$ is the Jordan curve formed by the segment $\{u=\log\frac2N,\ |v|\le\beta\}$ (the right side of $Q$),
the segments $\{v=\pm\beta,\ \log\frac2N\le u\le-\sqrt{1-\beta^2}\}$ and the arc $\{|w|=1\}\setminus\{u<0,\ |v|<\beta\}$. For
$Y=-\nabla_w\widetilde V_e$ (which is $C^1$ near $\partial T_{\rm out}$, where $p+e\ne0$) and the inward normals: on the first segment
$\langle Y,\partial_u\rangle=-\partial_tW/N>0$ (Lemma B's hypothesis on the closed right side); on $v=\pm\beta$, $\langle Y,\mp\partial_v\rangle=\pm\partial_v\widetilde V_e>0$
by (c); on the arc $\langle Y,-w\rangle=\langle\nabla\widetilde V_e,w\rangle>0$ by (b). By [GB, Lemma `lem:trap`] (stated for any $C^1$
field), no integral curve of $Y$, hence no gradient curve of $U_f$, leaves $T_{\rm out}$.
*(e) Conclusion.* $T_{\rm out}$ is compact, contains no critical point ((a), (c)) and exactly one zero, $b_0$. The separatrix $\delta_R$
crosses the open right side of $Q$, which lies on $\partial T_{\rm out}$, so it stays in $T_{\rm out}$ afterwards, and exactly as in Step 3(d)
it terminates at $b_0$.

**Step 5 ($a_c$ is the zero closest to $0$).** On $|\zeta|=1-\frac2N$: $|p|\ge(1-\frac2N)\bigl(1-(1-\frac2N)^N\bigr)\ge0.98(1-e^{-2})\ge0.84>\eta$,
so $p+e$ has exactly one zero in $|\zeta|<1-\frac2N$; since $r_0<1-\frac2N$ (because $\frac1{8N}<0.13\le(1-\frac2N)^N$), that zero is
$a_c/\varepsilon$. Every other zero $z$ of $f$ has $|z|\ge\varepsilon(1-\frac2N)>\varepsilon r_0\ge|a_c|$.

Steps 0–5 prove Proposition L1. $\square$ (Cross-check, `/tmp/bt_check/check2.py`: for random polynomial perturbations with
$\sup|e|=N^{-2}$, $N\in\{100,200\}$, four seeds each, the separatrices traced numerically from the saddle at $y\approx0.76$ land
in $D_0$ and in $\Xi_1$.)

### 1.4 Corollary: $N(a_0)\ge N$ on $\mathcal F_N\cap\mathcal P_0$

Let $f\in\mathcal F_N\cap\mathcal P_0$. By Proposition L1, for each $j$ the saddle $s_j$ has $n(s_j,a_c)\ge1$ and $n(s_j,b_j)\ge1$, with
$b_j\ne a_c$. By [GB, eq. `eq:Nincidence`], $N(a_c)\ge\#\{b_0,\dots,b_{N-1}\}=N$, and $a_c=a_0$. Hence
$\{N_0\ge N\}\supset\mathcal F_N\cap\mathcal P_0'$, with $\mathcal P_0'$ Borel and of full measure.

*On "global control of the flow".* No control of the flow outside $D(0,\varepsilon(1+\frac2N))$ is needed, and none is claimed.
Neighbourship is decided by local separatrix incidence: [GB, Lemma `lem:NS`] (via Lemma `lem:sides`(b) and Proposition `prop:global`)
shows that, for $f\in\mathcal P_0$, $n(s,a)n(s,b)\ge1$ with $a\ne b$ already implies that the ascending separatrices of $s$ lie in
$\partial B(a)\cap\partial B(b)$, wherever they go. The descending separatrices of the $s_j$ are followed only inside the trap
regions above. The global facts that are needed ((N1), (N2), area $\pi$, finiteness of degrees) are almost sure properties, encoded
in $\mathcal P_0'$, and intersecting with $\mathcal P_0'$ does not change probabilities.

### 1.5 Lemma G (the Gaussian ball)

**Lemma G.** For $N\ge100$, $\mathbb P(\mathcal F_N)\ge\exp(-\frac12N^2\log N-4N^2)$.

*Proof.* Let $R=\varepsilon(1+\frac3N)$, $\rho_k=R^k/\sqrt{k!}$, $\theta=\eta/21$. Since $(1+\frac3N)^{N+1}\le e^{3.03}\le21$,
$\rho_{N+1}\le21\kappa\varepsilon^{N+1}$, so $\sup_{|z|\le R}|f-g|\le\theta\rho_{N+1}$ implies $f\in\mathcal F_N$. The Taylor coefficients of
$g$ (in the basis $z^k/\sqrt{k!}$) are $a_{N+1}=1$, $a_1=-\varepsilon^N\kappa$, and $a_k=0$ otherwise. Let
$$\mathcal E=\bigcap_{k\ge0}\{|\xi_k-a_k|\le\delta_k\},\qquad \delta_{N+1}=\tfrac\theta4,\qquad \delta_k=\tfrac\theta4\,\tfrac{\rho_{N+1}}{\rho_k}\,2^{-|k-N-1|}\ (k\ne N+1).$$
On $\mathcal E$, $\sup_{|z|\le R}|f-g|\le\sum_k\delta_k\rho_k=\frac\theta4\rho_{N+1}(1+2\sum_{j\ge1}2^{-j})<\theta\rho_{N+1}$, so $\mathcal E\subset\mathcal F_N$.
By independence $\mathbb P(\mathcal E)=\prod_k\mathbb P(|\xi_k-a_k|\le\delta_k)$. For $k\le N$,
$\delta_k=\frac\theta4(R/2)^{N+1-k}\sqrt{k!/(N+1)!}\le\frac\theta4<1$, so $\mathbb P\ge1-e^{-\delta_k^2}\ge\delta_k^2/2$ for $k\ne1$, and
$\mathbb P\ge\delta_1^2e^{-(|a_1|+\delta_1)^2}\ge\delta_1^2/e$ for $k=1$; for $k=N+1$, $\mathbb P\ge(\theta/4)^2e^{-(1+\theta/4)^2}\ge(\theta/4)^2e^{-1.01}$.
For $k\ge N+2$, $\delta_k=\frac\theta4(2R)^{-(k-N-1)}\sqrt{k!/(N+1)!}\ge\frac\theta4\,9^{\,k-N-1}$ (as $\sqrt{N+2}/(2R)\ge9.8$). With
$\Lambda=\log(4/\theta)=\log84+2\log N$, at most $\Lambda/\log9$ of these $\delta_k$ are $<1$, each costing at most $2\Lambda+\log2$; the
others are $\ge1,9,81,\dots$ and cost in total at most $2\sum_i e^{-81^i}\le0.74$ (using $-\log(1-x)\le2x$ for $x\le\frac12$). Since
$\sum_{k=0}^N2\log\frac1{\delta_k}=2(N+1)\Lambda+(N+1)(N+2)\log\frac2R+\sum_{i=1}^{N+1}i\log i$, we get $-\log\mathbb P(\mathcal E)\le S_1+S_2+S_3+S_4$:
* $S_1=\sum_{i=1}^{N+1}i\log i\le\int_1^{N+2}x\log x\,dx=\frac{(N+2)^2}2\log(N+2)-\frac{(N+2)^2}4+\frac14\le\frac12N^2\log N-\frac14N^2+2.02N\log N+3.3$;
* $S_2=(N+1)(N+2)\log\frac2R\le(N^2+3N+2)\log4\le1.3863N^2+4.16N+2.78$;
* $S_3=2(N+1)\Lambda+(N+1)\log2+0.31\le4.04N\log N+9.56N+9.87$;
* $S_4=2\Lambda+1.01+\frac{\Lambda}{\log9}(2\Lambda+\log2)+0.74\le8.2\log^2N+7\log N+1.75\le2.1N$ (using $\Lambda\le3\log N$).

Total: $-\log\mathbb P(\mathcal E)\le\frac12N^2\log N+1.137N^2+6.06N\log N+15.8N+16\le\frac12N^2\log N+4N^2$ for $N\ge100$ (at
$N=100$ the lower-order terms add up to $4389\le2.863N^2=28630$, and their ratio to $N^2$ decreases). $\square$

(Exact evaluation of $-\log\mathbb P(\mathcal E)$, `/tmp/bt_check/check3.py`: $38052$ at $N=100$, against the analytic bound $38785$ and the target
$\frac12N^2\log N+4N^2=63026$; $\approx\frac12N^2\log N+1.18N^2$ at $N=1000$.)

### 1.6 Proof of Theorem L

For $N\ge100$: $\mathbb P(N_0\ge N)\ge\mathbb P(\mathcal F_N\cap\mathcal P_0')=\mathbb P(\mathcal F_N)\ge\exp(-\frac12N^2\log N-4N^2)$ by §1.4 and
Lemma G; and $\frac12N^2\log N+4N^2\le(\frac12+\frac4{\log100})N^2\log N\le1.37N^2\log N$. For $2\le N\le99$, monotonicity gives
$\mathbb P(N_0\ge N)\ge\mathbb P(N_0\ge100)\ge e^{-63026}\ge e^{-C\cdot4\log2}\ge e^{-CN^2\log N}$ with $C=22735$
($22735\cdot4\log2=63034.6$). $\square$

### 1.7 Remarks on (L)

* The exponent $\frac12N^2\log N$ is the cost of putting $N+1$ zeros into a disk of fixed radius, which is about
  $\exp(-(\frac12+o(1))N^2\log N)$ by the planar overcrowding estimate (Krishnapur, J. Stat. Phys. 2006). So no witness with all
  $N+1$ zeros in a bounded disk can do better than $\frac12$. Whether spread-out witnesses give a much larger probability is not
  addressed. The gap between (L) and (U) remains wide.
* The constructor's explicit form (constant $4$ for $N\ge100$) is confirmed with room to spare: $1.14$ suffices asymptotically, and
  $4$ already holds at $N=100$.

### 1.8 Other conventions for $N_0$

Palm convention: identical by [GB, Prop. `prop:palm`]. If $a_0$ is replaced by the zero closest to $0$, Proposition L1(1) shows
that on $\mathcal F_N$ this zero is $a_c$, so Theorem L holds verbatim.

---------------------------------------------------------------------------------------------------------------------------

## 2. Claim (U): upper bound

**Theorem U.** There are absolute constants $C,c>0$ such that $\mathbb P(N_0\ge N)\le C\exp(-c\sqrt N(\log N)^{3/2})$ for all $N\ge2$.
**Status: [proved]**, with [NSV] Theorems 1.2 and 1.4 as black boxes, in the exact form quoted in §2.1.

### 2.1 Black boxes (exact statements and hypotheses)

* **[NSV, Theorem 1.2 (partition)].** "Almost surely, each basin is bounded by finitely many smooth gradient curves (and, thereby,
  has area $\pi$), and $\mathbb C=\bigcup_{a\in\mathcal Z_f}B(a)$ up to a set of measure $0$." Only "every basin has area $\pi$" is used.
* **[NSV, Theorem 1.4 (long gradient curve)].** "Let $Q(w,s)$ be the square centered at $w$ with side length $2s$ [...]. Let $R\ge1$.
  The probability of the event that there exists a gradient curve joining $\partial Q(0,R)$ with $\partial Q(0,2R)$ does not exceed
  $Ce^{-cR(\log R)^{3/2}}$." Hypotheses and reading: $f$ is the GEF; a gradient curve is an integral curve (or an arc of one) of
  $\dot Z=-\nabla U(Z)$; "joining" means having a point on each of the two boundaries; $C,c$ are absolute. Measurability of the event is
  not discussed in [NSV], so the bound is read for the outer probability $\mathbb P^*$ (the proof in [NSV, §6] places the event inside
  a measurable event of that probability).
* **[NSV, Lemmas 2.4–2.6] (translation).** For $w\in\mathbb C$, $T_wf(z)=f(z+w)e^{-z\bar w-|w|^2/2}$ is again a GEF and
  $U_{T_wf}=U_f(\cdot+w)$, so the gradient curves of $U_{T_wf}$ are the translates by $-w$ of those of $U_f$. Hence, with
  $E(w,R)=\{$some gradient curve joins $\partial Q(w,R)$ with $\partial Q(w,2R)\}$: $\mathbb P^*(E(w,R))\le Ce^{-cR(\log R)^{3/2}}$ for every $w$
  and every $R\ge1$. ([NSV, §11] applies Theorem 1.4 to translated squares in the same way.)
* From [GB]: on the full-measure set $\mathcal P$, every basin is bounded (N2), and the gradient curve of any $z\in B(a)\setminus\{a\}$ terminates at $a$.
  $\{N_0\ge N\}$ is an event by [GB, Lemma `lem:Nmeas`].

### 2.2 Lemma U1 (area)

*Let $f\in\mathcal P$ be such that every basin has area $\pi$ and $0$ lies in a basin. Let $\rho>0$, and suppose that every basin meeting
$\bar D(0,2\rho)$ has diameter $\le\rho$. Then $N_0\le4\rho^2-1$.*

*Proof.* $0\in B(a_0)$, so $B(a_0)\subset\bar D(0,\rho)$. If $B(b)$ is a neighbour of $B(a_0)$, they share a gradient curve
$\gamma\subset\partial B(a_0)\cap\partial B(b)$. Take $q\in\gamma$: then $|q|\le\rho$, and $B(b)$ has points arbitrarily close to $q$, so it meets
$\bar D(0,2\rho)$. Hence $\operatorname{diam}B(b)\le\rho$ and $B(b)\subset\bar D(q,\rho)\subset\bar D(0,2\rho)$. The $N_0+1$ basins $B(a_0)$ and its
neighbours are pairwise disjoint open sets of area $\pi$ in $\bar D(0,2\rho)$, so $(N_0+1)\pi\le4\pi\rho^2$. $\square$

### 2.3 Lemma U2 (a large basin near the origin produces a long gradient curve)

*Let $\rho\ge8$ and $f\in\mathcal P$. If some basin $B=B(a)$ meeting $\bar D(0,2\rho)$ has $\operatorname{diam}B>\rho$, then $E(w,\rho/8)$ or
$E(w,\rho/4)$ occurs for some $w\in\mathbb Z[i]$ with $|w|\le3\rho+1$.*

*Proof.* There is $z\in B$ with $|z-a|>\rho/2$ (otherwise $B\subset\bar D(a,\rho/2)$). Pick $z_1\in B\cap\bar D(0,2\rho)$. Recall
$\zeta\in\operatorname{int}Q(w,s)$ if $|\zeta-w|<s$, and $\zeta\notin Q(w,s)$ if $|\zeta-w|>s\sqrt2$. Also, an arc running from a point outside
$Q(w,2s)$ to a point inside $Q(w,s)$ contains a sub-arc joining $\partial Q(w,s)$ with $\partial Q(w,2s)$ (intermediate value theorem for
$\|\zeta-w\|_\infty$).
*Case $|a|\le3\rho$.* Take $w\in\mathbb Z[i]$ with $|w-a|\le1/\sqrt2$. The gradient curve $\Gamma_z$ of $z$ terminates at
$a\in\operatorname{int}Q(w,\rho/8)$ (as $\rho/8\ge1$), while $|z-w|>\rho/2-0.71\ge\sqrt2\,\rho/4$, so $z\notin Q(w,\rho/4)$. Hence $E(w,\rho/8)$.
*Case $|a|>3\rho$.* Then $z_1\ne a$. Take $w\in\mathbb Z[i]$ with $|w-z_1|\le1/\sqrt2$, so $|w|\le2\rho+1$. The gradient curve of $z_1$ starts in
$Q(w,\rho/4)$ and terminates at $a$, where $|a-w|\ge\rho-0.71>\sqrt2\,\rho/2$, so $a\notin Q(w,\rho/2)$. Hence $E(w,\rho/4)$. $\square$

### 2.4 Proof of Theorem U

Let $N\ge256$ and $\rho=\sqrt N/2\ge8$, so that $4\rho^2-1=N-1$. Outside a null set, $f\in\mathcal P$, all basins have area $\pi$ and $0$ lies
in a basin. There, by Lemma U1, $N_0\ge N$ forces a basin meeting $\bar D(0,2\rho)$ with diameter $>\rho$, and then by Lemma U2 one of
the events $E(w,\rho/8)$, $E(w,\rho/4)$ with $w\in\mathbb Z[i]$, $|w|\le3\rho+1$ occurs. There are at most $\pi(3\rho+1+1/\sqrt2)^2\le40\rho^2=10N$
such $w$. Since $R(\log R)^{3/2}$ increases on $R\ge1$, countable subadditivity of $\mathbb P^*$ gives
$$\mathbb P(N_0\ge N)\le20C\,N\,e^{-c(\rho/8)(\log(\rho/8))^{3/2}}.$$
For $N\ge16^4$: $\rho/8=\sqrt N/16\ge N^{1/4}$, so $(\rho/8)(\log(\rho/8))^{3/2}\ge\frac1{128}\sqrt N(\log N)^{3/2}$ and
$\mathbb P(N_0\ge N)\le20CN\exp(-\frac c{128}\sqrt N(\log N)^{3/2})\le C'\exp(-\frac c{256}\sqrt N(\log N)^{3/2})$. Enlarging $C'$ covers $2\le N<16^4$. $\square$

### 2.5 Remarks on (U)

* **Why Theorem 1.4 and not Theorem 1.3.** Theorem 1.3 controls $\operatorname{diam}B_z$ for one fixed point $z$. At $z=0$ it bounds
  $\operatorname{diam}B(a_0)$ but says nothing about the neighbours. A union bound over a grid misses basins that contain no grid point,
  and basins of area $\pi$ can be thin. Theorem 1.4 controls every basin near the origin at once, through the gradient curves inside
  it.
* No large-deviation estimate for saddle counts is needed, unlike the route via $N_0\le S(a_0)$ sketched in [GB, §open].
* *Zero closest to $0$.* Let $a^*$ be the zero closest to $0$ and $G'=\{$every basin meeting $\bar D(0,3\rho)$ has diameter $\le\rho\}$. On $G'$,
  $|a^*|\le|a_0|\le\rho$, so $B(a^*)\subset\bar D(0,2\rho)$, its neighbours lie in $\bar D(0,3\rho)$, and $N(a^*)\le9\rho^2-1$. Lemma U2 holds with $2\rho,3\rho$
  replaced by $3\rho,4\rho$. With $\rho=\sqrt N/3$ the same bound follows, with other constants. The Palm version is identical to the stated one.

---------------------------------------------------------------------------------------------------------------------------

## Phase 1 summary

| Claim | Status | Comment |
|---|---|---|
| (L) $\mathbb P(N_0\ge N)\ge e^{-CN^2\log N}$, $N\ge2$ | **[proved]** | ring witness $\varepsilon=\frac12$, $\eta=N^{-2}$; $C=22735$ |
| (L) explicit $e^{-\frac12N^2\log N-4N^2}$, $N\ge100$ | **[proved]** | analytic cost $\frac12N^2\log N+1.14N^2+O(N\log N)$ |
| (U) $\mathbb P(N_0\ge N)\le Ce^{-c\sqrt N(\log N)^{3/2}}$ | **[proved]** | given [NSV] Thm 1.4 (long gradient curve) and Thm 1.2 (area $\pi$) |

*Phase 1 saved before any other file in `targets/basin-tails/` was opened.*

---------------------------------------------------------------------------------------------------------------------------

# PHASE 2 — comparison with `constructor_A.md` (level 1)

Phase 2 started after Phase 1 was saved. In `targets/basin-tails/` only `constructor_A.md` was opened (not the audit files, `NOTE.md`
or `code_A/`). Numbering checks were made against the NSV source: theorems there share the equation counter, and Definition 1.1 comes
first, so partition = Thm 1.2, basin diameter = Thm 1.3 and long gradient curve = Thm 1.4.

## P2.1 Line-by-line comparison

| Constructor (section) | Phase 1 counterpart | Agreement |
|---|---|---|
| §1 conventions: $a_0$ = sink of the basin of $0$, $N_0=N(a_0)$; (F1) = [GB] eq. `eq:Nincidence` | §0 | same convention; same key fact |
| §1 (NSV-LC) stated for $\partial Q(0,R)$, $\partial Q(0,2R)$, $R\ge1$, outer probability, translation | §2.1 | same statement and hypotheses |
| §2 Lemma U1: closures meeting $\bar D(0,\rho)$, diameter $\le\rho$ $\Rightarrow N_0\le4\rho^2-1$ | Lemma U1 (basins meeting $\bar D(0,2\rho)$) | same area argument; theirs has a slightly sharper hypothesis; both correct |
| §2 Lemma U2: dyadic scales $2^j\rho<d\le2^{j+1}\rho$, $R_j=2^j\rho/16$, grid $R_j\mathbb Z^2$, $129^2$ points per scale, $\rho\ge256$ | Lemma U2: two cases ($\lvert a\rvert\le3\rho$ / $>3\rho$), unit grid, $O(\rho^2)$ points, $\rho\ge8$ | different bookkeeping, same mechanism (NSV-LC on translated squares); each step of theirs checked |
| §2 Theorem U, $\rho=\sqrt N/2$ | §2.4 | identical |
| §3.1 model $g=z(z^N-r^N)$, $r=\frac12$, absolute perturbation $\varepsilon=r^{N+1}/(100N)$ on $\lvert z\rvert\le1$, class up to a factor $\lambda$ | §1.1: $g=\kappa(z^{N+1}-\varepsilon^Nz)$, relative perturbation $N^{-2}$ on $\lvert z\rvert\le\frac12(1+\frac3N)$ | same witness; different perturbation normalisation (affects only the $O(N^2)$ term) |
| Lemma 3.1 coordinates $v=N\log(z/r)$, $W_f=NU_f\circ\phi$, $zf'/f=1-P+E$ | §1.1 ($w=N\log\zeta$, $W=N\widetilde V_e$, $t=u+\log N$) | same coordinates up to translation; formulas checked |
| §3.2 box $Q=[x_c\pm1]\times[\pm\frac12]$, $x_c=\log\frac cN$ ($p=Ne^x\in[c/e,ce]$) | box $y\in[\frac14,2]$, $\lvert v\rvert\le\frac\pi4$ | equivalent choices |
| Lemma 3.2 bounds on $E$, $E'$ | Step 1 bounds on $\Psi$ | all numerical constants of Lemma 3.2 (i)–(iv) rechecked; correct (some tight, e.g. $101.05/0.47=215.0\le215$) |
| Lemma 3.3 (C) box signs | Step 2 | rechecked: $\partial_{yy}\ge0.230-0.002$, left $\ge0.75-0.277-0.001$, right $\le0.774-1.746+0.001$, top $\ge0.127-0.001$ |
| Lemma 3.3 (D) channel $T=[x_c+1,-0.7]\times[\pm\frac12]$: $\partial_xW_f<0$ (unimodality of $\psi$) | Step 4(c) corridor: modulus test, no critical points; ray inflow | different no-critical-point arguments; both correct |
| Lemma 3.3 (E) ring disc $\lvert v\rvert\le1$, $\operatorname{Re}\beta\ge0.415$ | Step 4(a)–(b), $1+wk'=\beta$, $\lvert wk'\rvert\le0.585$ | same quantity; the model value $0.574$ at $N=100$ is reproduced by both numerics |
| Lemma 3.3 (A),(B) + Lemma 3.6: central disc $\bar D(0,\frac14)$ and annulus $A_0$ up to the box's left radius $\rho_1$, with $\langle\nabla U_f,z\rangle>0$ on all of $A_0$ | Step 3: $\varepsilon D_0$ ($y=\frac18$) plus a polar strip (keyhole trap) | theirs is simpler (radial inflow on the whole annulus makes $\bar D(0,\rho_1)$ invariant); both correct |
| Lemma 3.4 general box lemma | Lemma B | identical |
| Lemma 3.5 funnel (trap in the $v$-plane, careful exit-time argument for the chart) | Step 4(d)–(e) | same; their chart argument is more explicit |
| Prop. 3.7 + rotation + scaling by $\lambda$ | Prop. L1, Step 0, §1.4 | same; both control only descending separatrices and use [GB] Lemma NS (no global flow control needed) |
| §4 Lemma 4.1: uniform precision $\delta_k=\varepsilon'\sqrt{k!}/(2(K+1))$ for $k\le K\approx N+1.7N/\log N$, Markov for the tail; bound $\frac12N^2\log N+3.85N^2$ | Lemma G: geometric weights $2^{-\lvert k-N-1\rvert}$ for all $k$; bound $\frac12N^2\log N+1.14N^2+O(N\log N)$ | different schemes; every inequality of theirs rechecked ($\Delta\le1.7N$, $K+1\le1.4N$, $\Lambda\le\frac12N\log N+0.44N$, $2(K+1)\Lambda\le N^2\log N+3.03N^2$ (3.015 at $N=100$), $\sum\log k!\ge\frac12N^2\log N-0.76N^2$) |
| §5 Theorem L, small $N$ by "enlarging $C$" | §1.6, explicit $C=22735$ | same; mine has an explicit constant |
| §6 (S1)–(S4), (M1)–(M2), constructions | §1.7, §2.5 remarks | heuristic/open; no verdict needed; (S2) and the Monte Carlo second differences rechecked |

## P2.2 Discrepancies

None of the discrepancies affects a proof.
1. **Theorem number (cosmetic).** The constructor's summary (§0, Theorem U tag) calls the long gradient curve theorem "NSV Thm 1.3", and
   (M2) speaks of "NSV's proof of Theorem 1.3" charging squares crossed by a long gradient curve. In NSV the long gradient curve
   theorem is Theorem 1.4 (label `th.longcurve`), and the square-charging argument is its proof (NSV §6); Theorem 1.3 is the
   basin-diameter theorem. Their §1 cites the correct statement by name and label, so the proofs are unaffected. Fix: replace "1.3" by
   "1.4" in both places.
2. **Description of $\mathcal P_0$ (cosmetic).** §1 lists "$0$ in a basin" among the properties of $\mathcal P_0$ and also calls $\mathcal P_0$
   translation invariant. These are incompatible, and [GB] defines $\mathcal P_0$ as $\{f\in\mathcal P:\deg(m)<\infty\ \forall m\}$. This is
   harmless, since $\{0\text{ lies in a basin}\}$ has full probability and is all that is used. Fix: intersect with that event explicitly.
3. **(S1) wording (cosmetic).** "some basin meeting $\bar D(0,\rho)$" should read "some basin whose closure meets $\bar D(0,\rho)$", to match the
   hypothesis of their Lemma U1 (or apply Lemma U1 with $\rho$ replaced by a slightly larger radius).
4. **Constants (no discrepancy).** Their analytic Gaussian bound is $\frac12N^2\log N+3.85N^2$ and mine is $\frac12N^2\log N+1.14N^2+O(N\log N)$; both
   give the claimed $4N^2$ for $N\ge100$. Their reported numerical excess, $\le1.90N^2$, is consistent with my exact evaluation for my
   scheme ($1.50N^2$ at $N=100$).
5. **Robustness / global flow control (no discrepancy).** Neither proof controls the flow globally, and neither needs to. Both reduce
   neighbourship to separatrix incidence on the full-measure set $\mathcal P_0$ ([GB] Lemma NS). The constructor states this explicitly
   (Remark (i) after Prop. 3.7).

## P2.3 Verdicts (level 1)

| Claim | Verdict | Basis |
|---|---|---|
| **(L)** $\mathbb P(N_0\ge N)\ge\exp(-CN^2\log N)$, $N\ge2$; explicit $\exp(-\frac12N^2\log N-4N^2)$ for $N\ge100$ | **VALID** | independently reconstructed (Phase 1, different perturbation scheme and constants); the constructor's §3–5 checked line by line, with no errors beyond the cosmetic items above |
| **(U)** $\mathbb P(N_0\ge N)\le C\exp(-c\sqrt N(\log N)^{3/2})$ | **VALID** (given NSV Thm 1.4, long gradient curve, and Thm 1.2, area $\pi$) | independently reconstructed; the constructor's §2 checked line by line; only discrepancy is the theorem number "1.3" (should be 1.4) |


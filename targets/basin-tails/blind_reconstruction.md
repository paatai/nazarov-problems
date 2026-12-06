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
  $|F'|\le N|E'|/(1-|E|)\le1.14/N$, $|F''|\le N(|E''|+|E'|^2)/(1-|E|)^2\le2.35/N$ (using $\eta=N^{-2}$).

**Step 2 (the box).** $\partial_t\Phi_N=1-\varepsilon_N^2-y\cos v$, $\partial_v\Phi_N=y\sin v$, $\partial_{tt}\Phi_N=-y\cos v$,
$\partial_{vv}\Phi_N=y\cos v$, and $1-\varepsilon_N^2\in[0.75,\,0.75+\frac{\log N}{2N}]\subset[0.75,0.774]$. On $Q$
($\frac14\le y\le2$, $|v|\le\frac\pi4$): $\partial_{tt}\Phi_N\le-0.1767$, $\partial_{vv}\Phi_N\ge0.1767$; on the left side
($y=\frac14$) $\partial_t\Phi_N\ge0.5$; on the right side ($y=2$) $\partial_t\Phi_N\le0.774-\sqrt2\le-0.640$; on the top/bottom
$\pm\partial_v\Phi_N\ge0.1767$. With Step 1 ($6.4/N\le0.064$, $11.3/N\le0.113$) all hypotheses of Lemma B hold for $W$.
Also $f\ne0$ on $\varepsilon e^{Q/N}$ ($|p|\ge0.916>\eta$). So $U_f$ has exactly one critical point $s_0$ in $\varepsilon Q$, a
nondegenerate saddle, with descending separatrices $\delta_L$, $\delta_R$ leaving through the open left side $\{y=\frac14\}$
and the open right side $\{y=2\}$. (Numerical cross-check for $e=0$, `/tmp/bt_check/check1.py`: the five margins are
$-0.181,\ 0.177,\ 0.528,\ -0.645,\ 0.177$ at $N=100$.)

<!-- PHASE1-PART2 -->

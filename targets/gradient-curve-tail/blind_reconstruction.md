# Blind reconstruction (level 1) — `gradient-curve-tail` (P037-Q2)

Role: blind reconstructor, **level 1** (only the hypotheses and the two claimed conclusions were given; no lemma statements).
Blindness: Phase 1 below was written and saved before any file in `targets/gradient-curve-tail/` other than this one was
opened. Sources used in Phase 1: the NSV source `data/src/P037/` (Nazarov–Sodin–Volberg, GAFA 2007), our paper
`paper/gef-basins/main.tex` (conventions, Lemma `lem:sink`, Lemma `lem:mtp`), and standard ODE/measure theory.
Scratch code: `/tmp/gct/` (not in the repository).

---------------------------------------------------------------------------------------------------------------------

## PHASE 1 — independent reconstruction

### 0. Setting, conventions, facts used

* $f(z)=\sum_{k\ge0}\xi_k z^k/\sqrt{k!}$ is the GEF and $U=\log|f|-\tfrac12|z|^2$, with $U=-\infty$ on the zero set $\mathcal Z_f$.
  We write $\Omega_f=\mathbb C\setminus\mathcal Z_f$ and $X=-\nabla U$. As a complex number, $\nabla U=\overline{f'/f}-z$.
* **Flow convention.** We use $\dot Z=-\nabla U(Z)$, which is NSV's convention (Introduction, and §8.1: "$\frac{dZ}{dt}=-\nabla U(Z(t))$")
  and our paper's ($\dot Z=-\nabla U(Z)$, $\operatorname{div}X=2$). On $\Omega_f$ we have $\Delta U=-2$, so
  $\operatorname{div}X=+2$ and $\operatorname{div}(\nabla U)=-2$. $\Phi^t$ denotes the flow of $X$ (forward, downhill) and
  $\Psi^t$ the flow of $+\nabla U$ (backward, uphill).
* For $z$ in a basin $B(a)$ with $z\ne a$, the forward trajectory $t\mapsto\Phi^t z$ is defined on $[0,\tau_z)$, and
  $\Phi^tz\to a$ as $t\uparrow\tau_z$. Here $\tau_z$ is the **time to reach the sink**, and
  $\ell_z:=\int_0^{\tau_z}|\nabla U(\Phi^tz)|\,dt$ is the **length of the trajectory from $z$ to its sink**. For $z\in\mathcal Z_f$
  we set $\tau_z=\ell_z=0$. We write $\mathrm{Bas}_f:=\bigcup_a(B(a)\setminus\{a\})$.

Facts used (all published, or proved in our paper):

* **(F1) Covariance.** [NSV Lemmas 2.4–2.6] For $w\in\mathbb C$, $T_wf(z)=f(w+z)e^{-z\bar w-|w|^2/2}$ is again a GEF,
  $U_{T_wf}(z)=U_f(z+w)$, and $T_{w'}T_{w''}f=c\,T_{w'+w''}f$ with $|c|=1$. Hence $\Phi^t_{T_wf}(z)=\Phi^t_f(z+w)-w$,
  $\tau^{T_wf}_z=\tau^f_{z+w}$ and $\ell^{T_wf}_z=\ell^f_{z+w}$.
* **(F2) Partition.** [NSV Thm 1.2 (partition) and its proof in NSV §7, which uses Thm 1.4 (long gradient curve)] Almost surely:
  * the zeros are simple;
  * every basin $B(a)$ is a bounded open set ("by the long gradient curve theorem, almost surely, all the basins are bounded");
  * the basins are pairwise disjoint, and Lebesgue-a.e. point of $\mathbb C$ lies in $\bigcup_aB(a)$.

  By stationarity, for each fixed $z$ we have $z\in\mathrm{Bas}_f\cup\mathcal Z_f$ a.s. (NSV, after Thm 1.2:
  $\mathbb P(z\in S)=\pi^{-1}\mathbb E\,m(S\cap\mathbb D)=0$, where $S$ is the union of the basin boundaries). Simplicity of
  the zeros is proved in our paper (§2).
* **(F3) Sinks.** [our paper, Lemma `lem:sink`] For a simple zero $a$ there is $\delta>0$ such that
  $\frac{d}{dt}|\Phi^tz-a|^2\le-1$ on $D(a,\delta)\setminus\{a\}$. Hence a trajectory converging to $a$ reaches $a$ in finite
  time ($\tau_z<\infty$), and $U(\Phi^tz)\downarrow-\infty$ as $t\uparrow\tau_z$.
* **(F4) Mass transport.** [our paper, Lemma `lem:mtp`] Let $\mu_f$ be measures on $\mathbb C\times\mathbb C$ such that
  $f\mapsto\mu_f(B_1\times B_2)$ is measurable and, on a translation-invariant full-measure set,
  $\mu_{T_kf}(B_1\times B_2)=\mu_f((B_1+k)\times(B_2+k))$ for all $k\in\mathbb Z[i]$. Then, with $Q=[0,1)^2$,
  $\mathbb E\,\mu_f(Q\times\mathbb C)=\mathbb E\,\mu_f(\mathbb C\times Q)$ in $[0,\infty]$.

  Measurability of the transports below follows as in our paper's Lemma `lem:meas`(c):
  * the forward flow domain $\{(t,z,f):0\le t<t_+(z,f)\}$ is open;
  * $(t,z,f)\mapsto\Phi^t_f z$ is continuous on it (continuous dependence on data and on the field $X_f$);
  * $\tau_z=t_+(z,f)$ on $\mathrm{Bas}_f$.

### 1. Deterministic lemmas (on the full-measure event of (F2))

**Lemma 1 (backward flow and Liouville).** Fix a zero $a$. Put $B:=B(a)\setminus\{a\}$ and $B_t:=\{z\in B:\tau_z>t\}$
for $t\ge0$. Then:

* (i) $\Psi^t$ is defined on all of $B$, and $\Psi^t(B)=B_t$;
* (ii) $\Phi^t:B_t\to B$ is a $C^\infty$ diffeomorphism with inverse $\Psi^t$, and $\det D\Psi^t\equiv e^{-2t}$;
* (iii) for every Borel $h:\mathbb C\to[0,\infty]$,
$$\int_{B_t}h(\Phi^tz)\,dm(z)=e^{-2t}\int_Bh\,dm .$$
  In particular $m(B_t)=e^{-2t}m(B)$.

*Proof.* Let $v\in B$. The backward orbit $s\mapsto\Psi^sv$ is part of the gradient curve of $v$, so each of its points
is non-critical (a nonconstant integral curve never meets an equilibrium) and has forward trajectory terminating at $a$.
Hence the orbit lies in $B$. Along it $U$ increases, so it stays in $K_v:=\overline{B(a)}\cap\{U\ge U(v)\}$. This set is
compact, because $B(a)$ is bounded and $U$ is continuous with values in $[-\infty,\infty)$, and it is disjoint from
$\mathcal Z_f$. A maximal solution of a smooth ODE that remains in a compact subset of the open domain exists for all
time, so $\Psi^sv$ is defined for every $s\ge0$.

If $z=\Psi^tv$, then $\Phi^tz=v$ and $\tau_z=t+\tau_v>t$, since $\tau_v>0$ for $v\ne a$. Thus $\Psi^t(B)\subset B_t$.
Conversely, if $z\in B_t$, then $v:=\Phi^tz$ lies on the same gradient curve and has $U(v)>-\infty$, so $v\in B$ and
$\Psi^tv=z$. So $\Psi^t:B\to B_t$ is a bijection with inverse $\Phi^t|_{B_t}$. Both maps are restrictions of time-$t$
flow maps, which are $C^\infty$ on their open domains, so $B_t=\Psi^t(B)$ is open.

Liouville's formula gives, for $J(s):=\det D\Psi^s(v)$, the equation $J'=(\operatorname{div}\nabla U)(\Psi^sv)\,J=-2J$
with $J(0)=1$, so $J(t)=e^{-2t}$. Part (iii) is the change of variables $z=\Psi^tv$. $\square$

**Lemma 2 (occupation identity in one basin).** For every Borel $g\ge0$ and every zero $a$,
$$\int_{B(a)}\Big(\int_0^{\tau_z}g(\Phi^tz)\,dt\Big)dm(z)=\tfrac12\int_{B(a)}g\,dm .$$

*Proof.* The integrand $(t,z)\mapsto\mathbf 1\{t<\tau_z\}\,g(\Phi^tz)$ is Borel on $[0,\infty)\times B$, because the flow
domain is open and the flow is continuous on it. By Tonelli and Lemma 1(iii), the left side equals
$\int_0^\infty\int_{B_t}g(\Phi^tz)\,dm\,dt=\int_0^\infty e^{-2t}\,dt\cdot\int_Bg=\frac12\int_Bg$. $\square$

**Lemma 3 (length, time and $U$).** Let $z\in\mathrm{Bas}_f$, and let $w:\mathbb R\to(0,\infty)$ be Borel with
$W(v):=\int_{-\infty}^vw(u)\,du<\infty$. Then
$$\ell_z^2\;\le\;W(U(z))\int_0^{\tau_z}\frac{dt}{w(U(\Phi^tz))}.$$

*Proof.* The function $u(t):=U(\Phi^tz)$ is $C^1$ on $[0,\tau_z)$, with $u'=-|\nabla U|^2<0$ and $u(t)\to-\infty$ as
$t\uparrow\tau_z$ (F3). So $u$ is a $C^1$ decreasing bijection $[0,\tau_z)\to(-\infty,U(z)]$. By Cauchy–Schwarz,
$$\ell_z=\int|\nabla U|\sqrt{w(u)}\cdot\frac{dt}{\sqrt{w(u)}}\le\Big(\int_0^{\tau_z}|\nabla U|^2w(u(t))\,dt\Big)^{1/2}\Big(\int_0^{\tau_z}\frac{dt}{w(u(t))}\Big)^{1/2}.$$
The substitution $u=u(t)$, $du=-|\nabla U|^2dt$, turns the first factor into $\int_{-\infty}^{U(z)}w=W(U(z))$. $\square$

With $w\equiv1$ restricted to a sub-arc, this gives the classical $\ell(\text{arc})^2\le t(\text{arc})\cdot\Delta U(\text{arc})$, which is
NSV Prop. 8.1 in disguise. The weight $w$ is what allows the whole trajectory, including the descent $U\to-\infty$ into the
sink, to be treated at once.

### 2. Claim (T)

**Proposition A (occupation identity).** Let $\varphi:H\to[0,\infty]$ be Borel and phase invariant, and put
$g_f(v):=\varphi(T_vf)$. Then
$$\mathbb E\int_0^{\tau_0}g_f(\Phi^t0)\,dt=\tfrac12\,\mathbb E\,\varphi(f).$$
In particular, for every Borel $F:[-\infty,\infty)\to[0,\infty]$,
$$\mathbb E\int_0^{\tau_0}F\big(U(\Phi^t0)\big)\,dt=\tfrac12\mathbb E\,F(U(0)),\qquad \mathbb E\,\ell_0=\tfrac12\mathbb E|\nabla U(0)|=\tfrac{\pi}{4}.$$

*Proof.* Let $\mu_f(E):=\int_{\mathrm{Bas}_f}\int_0^{\tau_z}\mathbf 1_E(z,\Phi^tz)\,g_f(\Phi^tz)\,dt\,dm(z)$.

*Covariance.* By (F1) and phase invariance, $g_{T_kf}(v)=\varphi(T_vT_kf)=\varphi(T_{v+k}f)=g_f(v+k)$. Substituting
$z\mapsto z+k$ then gives $\mu_{T_kf}(B_1\times B_2)=\mu_f((B_1+k)\times(B_2+k))$.

*Left side.* $\mu_f(Q\times\mathbb C)=\int_QG_f(z)\,dm(z)$ with $G_f(z):=\int_0^{\tau_z}g_f(\Phi^tz)\,dt=G_{T_zf}(0)$. Since
$T_zf\overset d=f$, Tonelli gives $\mathbb E\mu_f(Q\times\mathbb C)=\mathbb E\,G_f(0)$.

*Right side.* The basins are disjoint and cover a.e. point. Applying Lemma 2 to $\mathbf 1_Qg_f$ gives
$\mu_f(\mathbb C\times Q)=\sum_a\frac12\int_{B(a)}\mathbf 1_Qg_f=\frac12\int_Qg_f$, whose expectation is
$\frac12\mathbb E\varphi(f)$.

Now apply (F4). For the last formula:
* $U(v)=\log|T_vf(0)|$ and $|\nabla U(v)|=|(T_vf)'(0)/T_vf(0)|$ are phase invariant;
* $\nabla U(0)=\overline{\xi_1/\xi_0}$;
* $\mathbb E|\xi_1|\cdot\mathbb E|\xi_0|^{-1}=\frac{\sqrt\pi}{2}\cdot\sqrt\pi=\frac\pi2$.

$\square$

**Theorem T.** *For every $z\in\mathbb C$ and every $t\ge0$, $\ \Pr(\tau_z>t)=e^{-2t}$ (flow $\dot Z=-\nabla U$).* **[proved]**

*Proof.* Let $\mu_f(E):=\int_{\mathrm{Bas}_f}\mathbf 1\{\tau_z>t\}\mathbf 1_E(z,\Phi^tz)\,dm(z)$. It is covariant by (F1),
exactly as above.

*Left side.* $\mathbb E\mu_f(Q\times\mathbb C)=\int_Q\Pr(\tau_z>t)\,dz=\Pr(\tau_0>t)$, using (F1), $T_zf\overset d=f$ and
$z\in\mathrm{Bas}_f$ a.s.

*Right side.* By Lemma 1(iii) with $h=\mathbf 1_Q$,
$\mu_f(\mathbb C\times Q)=\sum_a\int_{B_t(a)}\mathbf 1_Q(\Phi^tz)\,dm=\sum_ae^{-2t}m(Q\cap B(a))=e^{-2t}$.

By (F4), $\Pr(\tau_0>t)=e^{-2t}$. Finally $\tau^f_z=\tau^{T_zf}_0$ and $T_zf\overset d=f$. $\square$

*Remarks on (T).*
* **Area $\pi$ is not used.** Only Liouville ($\operatorname{div}X=2$), boundedness of basins, and full measure of their
  union are needed. Corollaries: $\tau_z\sim\mathrm{Exp}(2)$, $\mathbb E\tau_z=\frac12$; and inside each basin
  $m\{z\in B(a):\tau_z>t\}=e^{-2t}m(B(a))=\pi e^{-2t}$ deterministically (this is NSV §8.1, "$dA/dt=-2A$").
* **Local sanity check.** Near a sink, $\tau\approx|z-a|^2/2$, so $m\{\tau\le s\}\approx2\pi s=\pi(1-e^{-2s})+O(s^2)$.
* **Cross-check without mass transport.** Average $\mathbf 1\{\tau_w>t\}$ over $w\in D(0,\rho)$. Basins inside the disk
  contribute exactly $e^{-2t}\times$ their area. Basins crossing the circle have total expected area at most
  $2\pi\rho\,\mathbb E\operatorname{diam}B_0+O(1)$, which is finite by NSV Thm 1.3. Hence
  $|\Pr(\tau_0>t)-e^{-2t}|\le C/\rho\to0$.
* **Other conventions.** If $\dot Z=-\kappa\nabla U$, times are divided by $\kappa$ and $\Pr(\tau_z>t)=e^{-2\kappa t}$. For
  example, $\dot z=-\partial_{\bar z}U=-\frac12\nabla U$ gives $e^{-t}$, and the potential $\log|f|^2-|z|^2=2U$ with
  $\dot Z=-\nabla(2U)$ gives $e^{-4t}$. Lengths do not depend on the time parametrisation, so (L) is convention-free.

### 3. Claim (L)

**Theorem L.** *For every $z\in\mathbb C$ and every $R\ge1$,*
$$\Pr(\ell_z>R)\;\le\;\big(1+e+4e^2R\big)e^{-2R}\;\le\;(1+e+4e^2)\,R\,e^{-2R}\;<\;34\,R\,e^{-2R}.$$
**[proved]**

*Proof.* By (F1) we may take $z=0$. Fix parameters $M\in\mathbb R$, $M_0\ge0$ with $M+M_0\ge0$, and $s>0$. Take the
weight
$$w(u)=1\ (u\ge-M),\qquad w(u)=e^{u+M}\ (u<-M).$$
Then $W(v)=e^{v+M}\le1$ for $v<-M$, and $W(v)=1+v+M$ for $v\ge-M$. So $W$ is nondecreasing and $W(v)\le1+(v+M)_+$.
Moreover
$$\int_0^{\tau_0}\frac{dt}{w(U_t)}=\int_0^{\tau_0}\mathbf 1\{U_t\ge-M\}\,dt+X\le\tau_0+X,\qquad
X:=\int_0^{\tau_0}F_M(U_t)\,dt,\quad F_M(u)=e^{-(u+M)}\mathbf 1\{u<-M\},$$
with $U_t=U(\Phi^t0)$.

*Expectation of $X$.* By Proposition A, $\mathbb EX=\frac12\mathbb E\,F_M(U(0))$. Here $U(0)=\log|\xi_0|$, and $|\xi_0|$ has
density $2re^{-r^2}$, so
$$\mathbb EX=\tfrac12\int_0^{e^{-M}}\frac{e^{-M}}{r}\,2re^{-r^2}\,dr\le e^{-2M}.$$
This holds for every real $M$.

*Event inclusion.* Put $K:=1+M_0+M$. On $\{U(0)\le M_0\}$ we have $W(U(0))\le K$. By Lemma 3, if $U(0)\le M_0$,
$\tau_0\le R^2/K-s$ and $X\le s$, then $\ell_0^2\le K\cdot R^2/K=R^2$. Hence
$$\{\ell_0>R\}\subset\{U(0)>M_0\}\cup\{\tau_0>R^2/K-s\}\cup\{X>s\}.$$

*Union bound.* Use $\Pr(U(0)>M_0)=\Pr(|\xi_0|^2>e^{2M_0})=\exp(-e^{2M_0})$, Theorem T for the second event (no conditioning
or independence is needed), and Markov's inequality for the third:
$$\Pr(\ell_0>R)\le\exp(-e^{2M_0})+e^{2s}e^{-2R^2/K}+\frac{e^{-2M}}{s}.$$

*Choice of parameters.* Take $M_0=\frac12\log(2R)$, $M=R-1-M_0$ (so $M+M_0=R-1\ge0$ and $K=R$), and $s=\frac12$. The three
terms become $e^{-2R}$, $e\cdot e^{-2R}$ and $2e^{2+2M_0}e^{-2R}=4e^2Re^{-2R}$. $\square$

*Remarks on (L).*
* **Where the exponent 2 and the factor $R$ come from.** Taking $K=R/\lambda$ instead, the error terms become
  $e^{-2\lambda R}$ and $e^{-2R/\lambda}$, so $\lambda=1$ is optimal: the "2" is where this method saturates. The factor
  $R$ is the price of $\Pr(U(0)>M_0)=\exp(-e^{2M_0})$, which forces $e^{2M_0}\approx2R$.
* **Probably not sharp.** Numerics (below) show a super-exponential tail. Heuristically, a trajectory of length $R$ needs
  either time $\gtrsim R^2/(\text{range of }U)$ or a long piece inside a deep well $\{U<-M\}$, which is very unlikely
  (compare NSV §8, tentacles and Thm 4.3). No sharper bound is claimed here.
* **Inputs from NSV.** Only (F1)–(F3), i.e. the partition and long-gradient-curve theorems through boundedness and covering.
  Neither the quantitative tails of NSV Thms 1.3/1.5 nor the area $\pi$ are used.
* **Interpretation.** If "$\ell_z$" were read as the length of the *whole* gradient curve through $z$ (from its α-limit to
  the sink), the statement would be a different one. Above, $\ell_z$ is the forward piece from $z$ to its sink, as in the
  task.

### 4. Numerics (evidence only)

Code: `/tmp/gct/sim.py` and `sim2.py` (scratch). Setup:
* GEF truncated at $N=120$ terms; the relative truncation error is below $10^{-9}$ on $|z|\le7$, and no trajectory left
  $|z|\le7$.
* Trajectory from $0$ integrated by RK4 in arclength, $dz/ds=-\nabla U/|\nabla U|$, $dt/ds=1/|\nabla U|$, with step
  $\min(0.05,\ 0.2|\nabla U|/(1+|(f'/f)'|))$.
* Stopped at Newton distance $|f/f'|<10^{-7}$; the remainder (length $\rho$, time $\rho^2/2$) is added.
* Step-halving test on 2000 samples: $|\Delta\tau|\le3.5\cdot10^{-4}$, $|\Delta\ell|\le4.6\cdot10^{-5}$.

**Run 1 ($2\cdot10^6$ independent GEFs):**
* $\mathbb E\tau=0.50006\pm0.00035$ (theory $\frac12$).
* $\mathbb E\ell=0.78537\pm0.00026$ (theory $\pi/4=0.78540$, Prop. A).
* $\Pr(\tau>t)/e^{-2t}$ for $t=0.25,0.5,1,\dots,5$: $1.000, 1.000, 0.999, 0.998, 1.006, 1.009, 1.002, 1.032, 1.014,
  0.985, 1.101$. Relative standard errors grow from $0.001$ to $0.10$ at $t=5$. KS test of $2\tau\sim\mathrm{Exp}(1)$:
  $p=0.93$.
* Tail of $\ell$:

| $R$ | $\Pr(\ell>R)$ | $Re^{-2R}$ | $34Re^{-2R}$ |
|---|---|---|---|
| 1.5 | $3.9\cdot10^{-2}$ | $7.5\cdot10^{-2}$ | 2.5 |
| 2 | $3.1\cdot10^{-3}$ | $3.7\cdot10^{-2}$ | 1.2 |
| 2.5 | $1.7\cdot10^{-4}$ | $1.7\cdot10^{-2}$ | 0.56 |
| 3 | $6\cdot10^{-6}$ (12 events) | $7.4\cdot10^{-3}$ | 0.25 |

  The local slope of $\log\Pr(\ell>R)$ steepens from $-3.5$ on $[1,1.25]$ to $-7.1$ on $[2.75,3]$, consistent with
  $e^{-cR^{\kappa}}$, $\kappa\approx1.8$–$1.9$. So (L) holds with a large margin, and its exponential rate $2$ is far from
  the truth.

**Run 2 ($4\cdot10^5$ samples, level-crossing-exact quadrature):**
* Occupation identity $\mathbb E\int_0^\tau F(U_t)\,dt=\frac12\mathbb EF(U(0))$:
  * $F=\mathbf 1\{u<-M\}$: $0.31663\pm0.00049$ vs $0.31606$ ($M=0$); $0.06358\pm0.00013$ vs $0.06329$ ($M=1$);
    $0.00917\pm0.00002$ vs $0.00907$ ($M=2$).
  * $F=F_M$: $0.7497$ vs $0.7468$; $0.1304$ vs $0.1295$; $0.01842$ vs $0.01820$.
  * The residual bias of about $1\%$ at large $M$ comes from the quadrature: $U(t)$ is concave near a sink, so the
    linear-in-$t$ interpolation of $U$ overestimates. A first run with a left-point rule was biased low by 2–17% for
    the same reason in the other direction; it was discarded.
* The pathwise inequality of Lemma 3 with the weight above ($M=0,1,2$) is never violated in $4\cdot10^5$ samples; the
  largest ratio of left to right side is $0.997$.

### 5. Phase 1 verdicts

| claim | Phase 1 tag | content |
|---|---|---|
| (T) $\Pr(\tau_z>t)=e^{-2t}$, all $z$, $t\ge0$ (flow $\dot Z=-\nabla U$) | **[proved]** | Liouville (Lemma 1) + ℤ[i]-mass transport (F4); needs only NSV partition / long-curve theorems |
| (L) $\Pr(\ell_z>R)\le CRe^{-2R}$, $R\ge1$ | **[proved]** with $C=1+e+4e^2<34$ | Lemma 3 (weighted Cauchy–Schwarz), Prop. A (occupation identity), Theorem T, Gaussian tail of $U(0)$, union bound; not sharp (numerics: super-exponential tail) |

---------------------------------------------------------------------------------------------------------------------
*(Phase 1 saved here, before any other file of the target folder was opened.)*

## PHASE 2 — comparison with `constructor_A.md` (read only after Phase 1 was saved)

Also read for context: NSV §12.2 (source `section12.tex`). It defines $\ell_z$ as the length of the part of $\Gamma_z$ from
$z$ to $a_z$, which is the reading used in Phase 1. It also asserts $\Pr(\tau_z>t)=e^{-2t}$ "using Liouville's theorem
(cf. Section 8)" without proof.

### Correspondence

| claim | constructor A | this reconstruction | same statement? |
|---|---|---|---|
| (T) | Lemma 2.1: Liouville, giving area $\pi e^{-2t}$ of $\{\tau>t\}$ in each basin. Lemma 2.2: ℤ[i]-mass transport *from each zero to the points of its basin with $\tau>t$*; uses area $\pi$ (NSV Thm 1.2) and zero intensity $1/\pi$ | Lemma 1: Liouville with general weight $h$. Theorem T: transport *$z\mapsto\Phi^tz$*; uses only Liouville and a.e. covering | yes: same convention $\dot Z=-\nabla U$, same rate 2 |
| (L) | Lemma 2.3 (Cauchy–Schwarz); Lemma 2.4 (terminal disc, depth $\mathrm{Dep}(a)$); Lemma 2.5 (Kac–Rice Palm formula); Cor. 2.6 (law of the sink = Palm law, via our paper's Prop. `palm`); Lemma 2.7 ($\Pr(\mathrm{Dep}(a_0)>K)\le14620e^{-2K}$); Theorem 1 (union bound, $C=e^2(C_1+2)\le1.1\cdot10^5$) | Lemma 3 (weighted Cauchy–Schwarz over the whole trajectory); Prop. A (occupation identity $\mathbb E\int_0^{\tau}g=\frac12\mathbb Eg(0)$); Theorem T; Theorem L ($C=1+e+4e^2<34$) | yes |

### Line-by-line check of A's proof of (T)

* **§1 conventions.** They match mine: $X=-\nabla U$, $\operatorname{div}X=2$, and $\tau_z(f)=\tau_0(T_zf)$ by covariance.
* **Lemma 2.1.** Each step matches my Lemma 1:
  * the backward orbit is bounded and lies in $\{U\ge U(y)\}$, so it stays in a compact subset of $\mathbb C\setminus\mathcal Z_f$;
  * hence it is global ([Iva] Lemma `flow`(b));
  * $\Phi^t:E_t(a)\to\Omega_a$ is a bijective $C^1$ diffeomorphism with Jacobian $e^{2t}$;
  * $\pi=e^{2t}m_2(E_t(a))$.

  *Cosmetic:* "$\Omega_a$ is invariant under the flow in both time directions" holds forward only up to the arrival time
  at $a$. Only backward invariance is used, so this has no effect.
* **Lemma 2.2.** Correct.
  * Measurability: $\sigma_k$ is the hitting time of the level $U(z)-k$, continuous on $W_k$ by the implicit function
    theorem, and $\sigma_k\uparrow\tau_z$ (the "$\sup\sigma_k<\tau_z$ is impossible" argument is right). This is more
    explicit than my Phase 1 sketch.
  * Transport: covariance holds; $\mathbb E\mu(Q\times\mathbb C)=\pi e^{-2t}\cdot\frac1\pi$; $\mathbb E\mu(\mathbb C\times Q)=\Pr(\tau_0>t)$.
* **Omission, not an error.** A does not discuss other time normalisations, which the task asks for. A uses the
  NSV/paper convention, which is the one in the claim. Phase 1 §2 supplies $e^{-2\kappa t}$ for $\dot Z=-\kappa\nabla U$
  and notes that (L) is convention-free.

### Line-by-line check of A's proof of (L)

* **Lemma 2.3.** Correct. It is the case $w\equiv1$ on a sub-arc of my Lemma 3.
* **Cone condition and Lemma 2.4.**
  * The identity $\nabla U\cdot\overline{(z-a)}=1+e$, with $e=(\overline{g'/g}-z)\overline{(z-a)}$, is correct.
  * $|e|\le\frac14$ gives $\Re(1+e)\ge\frac34>\frac58\ge\frac12|1+e|$.
  * (ii): $\frac{d}{d\tau}|Z-a|\le-\frac12|\dot Z|<0$, and the sup argument is right (strict decrease gives
    $|Z(\tau^*)-a|<\rho$). The length after entry is at most $2|Z(\tau_1)-a|\le2\rho\le1$, since $\rho\le\frac12$ for
    $j\ge1$. Termination follows from Lemma `flow`(b) and Lemma `sink`.
  * (iii) is correct.
  * (iv) is correct: at the first entry point $q$, $U(q)\ge-\mathrm{Dep}(a)$ and $\tau_1\le\tau_z$.
* **Lemma 2.5 (Palm formula).** Correct.
  * $I_\varepsilon\to I$ pathwise, by the change of variables $y=f(w)$ near each zero.
  * $\mathbb EI_\varepsilon$ via $g=T_wf$, using $f'(w)e^{-|w|^2/2}=g'(0)+\bar wg(0)$, and the limit
    $\frac1\pi\mathbb E[|\xi_1|^2\varphi(f^{(0)})]$.
  * Uniform integrability by Scheffé on $J_\varepsilon$; extension from bounded continuous to Borel $\varphi$.
* **Cor. 2.6.** Correct (our paper's Prop. `palm`).
* **Lemma 2.7.** Correct.
  * With $\rho_*=\min(\frac1{2\sqrt2},\frac s{16B})$: $|\psi|\ge\frac s2$ and $|e|\le\frac18+\frac18$ on $0<|z|\le\rho_*$.
  * A dyadic radius lies in $[\rho_*/2,\rho_*]$ and is at most $\frac12$.
  * Lemma 2.4(iii) gives $\min U\ge\log(\rho_*s/4)-\frac1{16}$, so $\mathrm{Dep}>K$ implies $s^2<X$.
  * $\mathbb E[|\xi_1|^2\mathbf 1\{|\xi_1|^2<x\}]\le x^2/2$, and $\xi_1$ is independent of $B$.
  * Constants recomputed: $\sum_{k\ge2}(k-1)2^{2-k}/\sqrt{k!}=1.32905\le1.3291$, and
    $\frac12(21037.5+8198.4)=14617.9\le14620$.
* **Theorem 1.** Correct.
  * $x\ge S-\frac12\log S$, also checked numerically at $S=2,3,5,10$.
  * Event inclusion: $\ell_0>S+1$ forces $U(0)+\mathrm{Dep}(a_0)>0$, after which the product bound applies.
  * The three probabilities: $e^{-2x}\le Se^{-2S}$; $e^{-S^2}\le Se^{-2S}$ for $S\ge2$; $C_1Se^{-2S}$.
  * Constant: $C=e^2(C_1+2)=1.0804\cdot10^5$. For $1\le R<3$, $Ce^{-6}\approx268>1$.
* **Remarks (a)–(c).** They agree with my Phase 1 remarks: only the partition and long-curve theorems are used, the rate
  2 is the limit of the method, and the factor $R$ comes from logarithmic slack.

### Discrepancies recorded (none affects validity)

1. **Route for (T).** The two mass transports differ. A's needs area $\pi$ and intensity $1/\pi$; mine needs neither.
   Both are correct.
2. **Route for (L).** A uses a terminal disc and the Palm tail of the sink depth; I use a weighted Cauchy–Schwarz and the
   occupation identity. The skeleton is the same three-event union bound: $U(z)$ high, $\tau_z>R-O(\log R)$, deep sink.
   The deep event costs $e^{-2\cdot\text{depth}}$ in both (A: $C_1e^{-2K}$; here $\mathbb EX\le e^{-2M}$), and the factor
   $R$ has the same origin. My route avoids Kac–Rice and the Palm identification. A's route yields Lemma 2.7, which is of
   independent use.
3. **Constants.** A has $C\le1.1\cdot10^5$; I have $C=1+e+4e^2<34$. Both are correct.
4. **Cosmetic.** The wording of Lemma 2.1 noted above.
5. **Missing convention discussion in A.** Minor.
6. **By-product not in A.** The exact identity $\mathbb E\ell_z=\pi/4$, and more generally
   $\mathbb E\int_0^{\tau_z}g(\Phi^tz)\,dt=\frac12\mathbb Eg(z)$ for stationary $g\ge0$ (Prop. A). Numerically,
   $\mathbb E\ell=0.78537\pm0.00026$. This may be worth a ledger entry and a literature check.
7. **Numerics.** My data cover $R\le3$ and are consistent with both proofs: the upper bound holds by a wide margin. They
   cannot test A's large-$R$ claims (Conjecture 4.1 $\Lambda=R^{3/2+o(1)}$, Cor. 5.3 conditional on RS); the apparent
   small-$R$ curvature ($\kappa\approx1.8$–$1.9$ on $[1.5,3]$) is pre-asymptotic and does not contradict them.
8. **Outside this reconstruction.** A's Prop. 3, Lemma 5.1, Prop. 5.2 and the spiral construction get no verdict here.
   Spot checks found no error: the event inclusion of Prop. 3, and in Lemma 5.1 the identity $L_X\omega=2\omega$ for
   $\omega=\iota_Xdx\wedge dy$ together with the pullback under the variable-time hitting map (valid since $\omega(X)=0$).

### Verdicts (level 1)

| claim | verdict | notes |
|---|---|---|
| (T) $\Pr(\tau_z>t)=e^{-2t}$ for all $z$, $t\ge0$ (flow $\dot Z=-\nabla U$; $e^{-2\kappa t}$ for $\dot Z=-\kappa\nabla U$) | **VALID** | independent proof (Liouville + mass transport) agrees with A's Lemmas 2.1–2.2 |
| (L) $\Pr(\ell_z>R)\le C\,R\,e^{-2R}$ for $R\ge1$, absolute $C$ | **VALID** | independent proof by a different route agrees with A's Theorem 1; $C<34$ here, A's $C\le1.1\cdot10^5$ also verified; the bound is not sharp (numerics: super-exponential tail) |

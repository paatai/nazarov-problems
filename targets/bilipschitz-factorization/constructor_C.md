# Constructor C (third pass) — N082: the free amplitude, the resonant component, and the test case S8

Target: (Q2-int) of `NOTE.md` §2, starting from the test case S8 ($q\equiv\lambda$, $u$ containing rescaled rings with a gap at many
points and scales). Literature status of N082: STILL OPEN. Read: `NOTE.md`, `AUDIT.md`, `constructor_A.md` (cited [A]),
`constructor_B.md` ([B]), `paper/bilipschitz-factorization/main.tex` ([P]). Owner directive respected: no constants are chased.

## 0. Summary

Tags: **[proved]** = complete proof in this file (unaudited), from cited facts stated with hypotheses; **[conditional on X]**;
**[heuristic]** = first-order computation or model argument, not a proof; **[numerical]**; **[failed]**.

**Outcome in one sentence.** (Q2-int) is **not** decided. I give an exact parametrization of all admissible maps by one real function
$\rho$ which is Lipschitz for the flat metric $|\nabla u|\,|dz|$, isolate exactly which real component of the amplitude can create
non-bi-Lipschitz behaviour (it is $\operatorname{Re}c$; $\operatorname{Im}c$ is exactly harmless in the resonant model), and show at
first order that every resonant configuration I could build from rings with gaps (one gap; several gaps on one ring; a resonant
sector with a narrow return channel; separated rings) can be cancelled by a choice of $\rho$, because of a flux identity. So the
evidence from S8 points to the **positive** direction for S8, but no uniform nonlinear bound is proved. The smallest missing lemma
(§6) is a multiscale patching statement (ML) for $\rho$; a naive first-order version of it is **false** (Proposition 4(d)), and
every argument that tests moduli only on round circles at all scales provably cannot prove it (Proposition 6(d)).

Claims.
1. **Proposition 1 (exact parametrization by one real function)** [proved]. For fixed $\varphi$, the admissible maps are exactly
   the maps with amplitude $c=\varphi^2-i\,\nabla\rho/\nabla u$ (complex quotient of gradients), $\rho$ real, $\rho\in W^{1,2}_{\rm loc}$,
   $|1-c|\le k|1+c|$; $\rho=\tilde v-v$ is the difference between the conjugate of the admissible map and the NPS stream function.
   (A restatement of [A] Theorem 1 / §7; the form $c=\varphi^2-i\nabla\rho/\nabla u$ is new in this form.)
2. **Proposition 2 (which derivative of $\rho$ moves which part of $c$)** [proved]. $\operatorname{Re}c=\varphi^2+\partial_\perp\rho/|\nabla u|$,
   $\operatorname{Im}c=-\partial_\parallel\rho/|\nabla u|$ ($\partial_\parallel$ along $\nabla u$, $\partial_\perp$ along the level lines of $u$). The
   condition $K\le1+C\|q\|$ is equivalent (up to constants) to: $\rho$ is $O(\|q\|)$-Lipschitz for the path metric
   $d_u(z_1,z_2)=\inf_\gamma\int_\gamma|\nabla u|\,|dz|$.
3. **Proposition 3 (real amplitudes)** [proved]. $c$ is real a.e. iff $\rho$ is locally constant along the gradient lines of $u$; locally
   $c=\varphi^2(1+G'(v))$, i.e. $\tilde v=v+G(v)$. This class contains the NPS map and all single-point fixes $\varphi\mapsto\varphi/\varphi(z^*)$
   of [P, Remark rem:single], and is strictly larger than the constant-amplitude class of [A] Theorem 5.
4. **Proposition 4 (pole-phase model with radial amplitude: exact criterion)** [proved]. For $\mu=\kappa(|z|)\,z/\bar z$ with
   $\kappa=(1-c)/(1+\bar c)$, the solution is $h(z)=z\exp\tau(\log|z|)$, $\tau'=(1-c)/\operatorname{Re}c$, and $h$ is bi-Lipschitz on
   $D(0,R)$ iff $\int_{s_1}^{s_2}\frac{1-\operatorname{Re}c(e^s)}{\operatorname{Re}c(e^s)}\,ds$ is bounded for $s_1<s_2<\log R$. So exactly one real
   function, $\operatorname{Re}c$, matters; $\operatorname{Im}c$ (spiralling) is harmless **exactly**. (d) Consequence: a criterion that
   only asks for bounded first-order Beurling sums $\operatorname{Re}B\mu$ is false (imaginary $\kappa$: first order zero, exact exponent
   $-2\gamma^2/(1+\gamma^2)$).
5. **Proposition 5 (flux identity and jump budget)** [proved]. The flat length of a level arc of $u$ equals the flux of $\nabla u$
   through it, and along a level arc $\sigma$, $\int_\sigma(\operatorname{Re}c-\varphi^2)\,|\nabla u|\,ds=\pm[\rho]_\sigma$ (the jump of $\rho$
   between its endpoints). Single-valuedness of $\rho$ (the disc is simply connected) is the only global constraint on the jumps.
6. **S8, first-order analysis (§5)** [heuristic]. At a gap the first-order radial stretch rate is the log-scale average of
   $1-\operatorname{Re}c$ over the inner half circles, i.e. $2m(z_g)+[\rho]_{I_r}/(\pi A)$; it is cancelled by a jump
   $[\rho]_{I_r}\approx-2\pi A\,m(z_g)$ across the inner arc, and by Proposition 5 the compensating jump fits into the return region
   within the budget $|\nabla\rho|\le\theta|\nabla u|$ once $\theta>2\sup|m|$. Checked for: one gap; $k$ gaps on one ring; a resonant
   sector of angle $2\pi-\eta$ with a return channel of angle $\eta$ (the channel is itself resonant; the total can still be zeroed);
   separated rings with different values $m(z_i)$; arg-type sectors (where the radial derivative of $\rho$, which is unconstrained,
   does the cancelling). I found **no** first-order obstruction. **(B) negative direction: [failed]** — no configuration defeating all
   amplitudes was found; §5.3 explains why the flux identity defeats the natural "cycle of strips" attempt; §5.4 lists the two places where an
   obstruction could still hide.
7. **Real-amplitude class (§5.5)** [heuristic]: a mechanism by which the real class could fail (two resonant strips on the same tube
   of gradient lines with different $\varphi$) — not made rigorous (constructing $F$ with prescribed gradient-line topology is the gap).
8. **Proposition 6 (§5.6)** [proved, using the cited local quasisymmetry (T4)]. (a) $\operatorname{mod}h(A(z_0;r,R))\ge\int_r^R\frac{dt}{t\langle K^T\rangle(t)}$ with the
   tangential dilatation $K^T$ (exact in the pole model); (c) the one-sided target $|Dh|\le L$ on $\frac12\mathbb D$ is equivalent to uniform lower bounds
   $\operatorname{mod}h(A(z_0;r,\frac14))\ge\log\frac1{4r}-M$; (d) the second-order term of $K^T$ has mean $2|\mu|^2/(1-|\mu|^2)>0$ over centres, so the circle-based
   sufficient condition holds only for conformal maps.
9. **Missing lemma (§6)**: (ML) multiscale patching of $\rho$ giving uniform lower bounds for moduli of images of small round annuli;
   split into (ML1) first-order and (ML2) nonlinear. Evidence for: Propositions 4–5, §5.2–5.3, [B]'s Dini mechanism. Evidence
   against: critical points with spread-out values of $v$ (§5.4(i)), Proposition 4(d), Proposition 6(d), §5.5.

No numerics were run (time box); nothing below depends on numerics. Ledger in §8.

## 1. Setting and cited facts

$q\in C^\infty(\overline{\mathbb D})$ real, $\varphi>0$ a solution of $\Delta\varphi+q\varphi=0$ with $0<\inf\varphi\le\sup\varphi<\infty$,
$F$ a solution, $u=F/\varphi$ non-constant, $m=\frac{1-\varphi^2}{1+\varphi^2}$. Complex notation for vectors: $\nabla f=f_x+if_y=2f_{\bar z}$ for real
$f$; $i\nabla f=(-f_y,f_x)$ is $\nabla f$ rotated by $+\pi/2$. For real $f,g$: $\nabla f/\nabla g=f_{\bar z}/g_{\bar z}=f_{\bar z}/\overline{g_z}$ (where
$\nabla g\neq0$), and $\operatorname{Re}(\nabla f\,\overline{\nabla g})=\nabla f\cdot\nabla g$, $\operatorname{Im}(\nabla f\,\overline{\nabla g})=\nabla f\cdot(-i\nabla g)$ in
the vector sense, i.e. $\operatorname{Im}(\nabla f\,\overline{\nabla g})=f_yg_x-f_xg_y$.

Cited facts (all used in [A], [B], [P] and audited there):
- (T1) [A, Theorem 1] = [P, Theorem D]: $(U,h)$ is an admissible factorization with $h$ an orientation-preserving $\frac{1+k}{1-k}$-qc
  homeomorphism iff $\mu_h=\kappa\,\overline{u_z}/u_z$ a.e. with $\kappa=(1-c)/(1+\bar c)$, where $c=-i\tilde v_{\bar z}/\overline{u_z}$,
  $\tilde v=\operatorname{Im}(W\circ h)$, $W$ holomorphic with $\operatorname{Re}W=U$; $c$ satisfies $|1-c|\le k|1+c|$ a.e. and
  $\operatorname{Re}\partial_z(c\,\overline{u_z})=0$; conversely every measurable $c$ with these two properties gives an admissible
  $h:\mathbb D\to\mathbb D$, $h(0)=0$, unique up to rotation. The NPS map is $c=\varphi^2$, $\tilde v=v$, $v_x=-\varphi^2u_y$, $v_y=\varphi^2u_x$.
- (T2) $\operatorname{Crit}(u)$ is discrete [P, Lemma similarity]; $u\in C^\infty$.
- (T3) Measurable Riemann mapping theorem and Stoilow factorization [P, (S1),(S2)].

## 2. The free amplitude as one real function

**Proposition 1** [proved]. Let $k<1$. The map $\rho\mapsto c_\rho:=\varphi^2-i\,\nabla\rho/\nabla u$ is a bijection from
$\{\rho:\mathbb D\to\mathbb R,\ \rho\in W^{1,2}_{\rm loc}(\mathbb D)\}/\mathbb R$ onto the set of measurable $c$ satisfying the two conditions
of (T1) with $\nabla\rho\in L^2_{\rm loc}$, restricted to those $\rho$ with $|1-c_\rho|\le k|1+c_\rho|$ a.e. Hence the admissible
$\frac{1+k}{1-k}$-qc maps (normalized, modulo rotations) are exactly the maps $h_\rho$ with
$$\mu_{h_\rho}=\frac{1-c_\rho}{1+\overline{c_\rho}}\cdot\frac{\overline{u_z}}{u_z},\qquad c_\rho=\varphi^2-i\frac{\nabla\rho}{\nabla u},$$
and the conjugate of the admissible map is $\tilde v=v+\rho$.

*Proof.* (i) Every $c_\rho$ satisfies $\operatorname{Re}\partial_z(c\,\overline{u_z})=0$: with $\nabla\rho/\nabla u=\rho_{\bar z}/\overline{u_z}$,
$c_\rho\overline{u_z}=\varphi^2\overline{u_z}-i\rho_{\bar z}\in L^2_{\rm loc}$; $\operatorname{Re}\partial_z(\varphi^2\overline{u_z})=\operatorname{Re}\partial_z(\varphi^2u_{\bar z})=\frac14\operatorname{div}(\varphi^2\nabla u)=0$
[A, Lemma 1.1(a)], and $\partial_z(-i\rho_{\bar z})=-\frac i4\Delta\rho$ is $i$ times a real distribution. (ii) Conversely let $c$ satisfy the
conditions of (T1); then (T1)(ii) produces $\tilde v\in W^{1,2}_{\rm loc}$ real with $\tilde v_{\bar z}=ic\,\overline{u_z}$. The NPS stream function
satisfies $v_{\bar z}=\frac12(v_x+iv_y)=\frac12\varphi^2(-u_y+iu_x)=i\varphi^2\,\overline{u_z}$. Put $\rho=\tilde v-v$, real, in $W^{1,2}_{\rm loc}$; then
$\rho_{\bar z}=i(c-\varphi^2)\overline{u_z}$, i.e. $c=\varphi^2-i\rho_{\bar z}/\overline{u_z}=c_\rho$ off the null set $\operatorname{Crit}(u)$.
(iii) Injectivity modulo constants: $c_{\rho_1}=c_{\rho_2}$ a.e. gives $\nabla(\rho_1-\rho_2)=0$ a.e. off $\operatorname{Crit}(u)$, so $\rho_1-\rho_2$
is constant ($\mathbb D$ connected, $W^{1,2}_{\rm loc}$). The last sentence is (T1) with $\tilde v_{\bar z}=v_{\bar z}+\rho_{\bar z}$. $\square$

**Proposition 2** [proved]. Off $\operatorname{Crit}(u)$ write $\hat e_\parallel=\nabla u/|\nabla u|$, $\hat e_\perp=i\nabla u/|\nabla u|$ (unit vectors along
the gradient and along the level line), $\partial_\parallel\rho=\nabla\rho\cdot\hat e_\parallel$, $\partial_\perp\rho=\nabla\rho\cdot\hat e_\perp$. Then
$$\operatorname{Re}c_\rho=\varphi^2+\frac{\partial_\perp\rho}{|\nabla u|},\qquad \operatorname{Im}c_\rho=-\frac{\partial_\parallel\rho}{|\nabla u|}. \tag{2.1}$$
Consequently, with $\theta_0:=\sup|1-\varphi^2|$:
(a) if $|\nabla\rho|\le\theta|\nabla u|$ a.e. and $\theta+\theta_0<1$, then $h_\rho$ is $K$-qc with $K\le\frac{1}{1-\theta-\theta_0}$;
(b) if $h_\rho$ is $\frac{1+k}{1-k}$-qc, then $|\nabla\rho|\le\big(\frac{2k}{1-k}+\theta_0\big)|\nabla u|$ a.e.;
(c) for $\theta\ge0$: $|\nabla\rho|\le\theta|\nabla u|$ a.e. iff $\rho$ (continuous representative) satisfies $|\rho(z_1)-\rho(z_2)|\le\theta\,d_u(z_1,z_2)$, where
$d_u(z_1,z_2)=\inf\{\int_\gamma|\nabla u||dz|:\ \gamma\subset\mathbb D\text{ rectifiable from }z_1\text{ to }z_2\}$.

*Proof.* $-i\nabla\rho/\nabla u=-i\nabla\rho\,\overline{\nabla u}/|\nabla u|^2$. Write $\nabla\rho=|\nabla\rho|e^{i\alpha}$, $\nabla u=|\nabla u|e^{i\beta}$; then
$-i\nabla\rho\overline{\nabla u}=|\nabla\rho||\nabla u|(\sin(\alpha-\beta)-i\cos(\alpha-\beta))$, and $\hat e_\perp=e^{i(\beta+\pi/2)}$ gives
$\partial_\perp\rho=|\nabla\rho|\cos(\alpha-\beta-\pi/2)=|\nabla\rho|\sin(\alpha-\beta)$, $\partial_\parallel\rho=|\nabla\rho|\cos(\alpha-\beta)$. This is (2.1).
(a) $|1-c|\le\theta_0+\theta$ and $|1+c|\ge2-\theta_0-\theta$, so $|\kappa|=|1-c|/|1+c|\le k:=\frac{\theta+\theta_0}{2-\theta-\theta_0}$ and
$\frac{1+k}{1-k}=\frac{2}{2-2(\theta+\theta_0)}=\frac1{1-\theta-\theta_0}$. (b) $|1-c|\le k|1+c|\le k(2+|1-c|)$ gives $|1-c|\le\frac{2k}{1-k}$, and
$|\nabla\rho|/|\nabla u|=|c-\varphi^2|\le|1-c|+\theta_0$. (c) "$\Rightarrow$": $|\nabla u|$ is locally bounded, so $\rho\in W^{1,\infty}_{\rm loc}$ is locally
Lipschitz; for a $C^1$ path $\gamma$ the composition $\rho\circ\gamma$ is absolutely continuous with $|(\rho\circ\gamma)'|\le\theta|\nabla u(\gamma)||\gamma'|$
for a.e. parameter provided $\gamma$ meets the null set where the bound fails in a null set of parameters; this holds for a.e. parallel
translate of $\gamma$ (Fubini), and the inequality passes to the limit by continuity of $\rho$ and $|\nabla u|$; general rectifiable
paths are approximated uniformly by $C^1$ paths with $\int|\nabla u||dz|$ converging. "$\Leftarrow$": at a point of differentiability
$z$ of $\rho$ (a.e., Rademacher), $d_u(z,z+te)\le t\max_{[z,z+te]}|\nabla u|$, so $|\nabla\rho(z)\cdot e|\le\theta|\nabla u(z)|$ for every unit $e$. $\square$

So: **the admissible maps with $K\le1+C\|q\|$ are, up to constants in $C$, the maps $h_\rho$ with $\rho$ an $O(\|q\|)$-Lipschitz function
for the flat metric of $u$.** The NPS map is $\rho=0$. The fix of [P, Remark rem:single] is also of this form: with
$\varphi_1=\varphi/\varphi(z^*)$ one has $u_1=F/\varphi_1=\varphi(z^*)u$, the same phase $\overline{u_z}/u_z$, and $F=\varphi_1(U_1\circ h)=\varphi\,((U_1/\varphi(z^*))\circ h)$, so
the NPS map of $\varphi_1$ is admissible for $\varphi$, with $c=\varphi_1^2=\varphi^2/\varphi(z^*)^2$, i.e. $\rho=(\varphi(z^*)^{-2}-1)\,v$ (Proposition 3 with
$G'\equiv\varphi(z^*)^{-2}-1$).

**Proposition 3 (real amplitudes)** [proved]. $c_\rho$ is real a.e. iff $\partial_\parallel\rho=0$ a.e., i.e. iff $\nabla\rho$ is a.e. parallel
to $\nabla v$. If moreover $\rho\in C^1$ and $G$ is $C^1$ with $\rho=G(v)$ on an open set $V$, then $c_\rho=\varphi^2(1+G'(v))$ on $V$.
Conversely, on any open set $V\subset\mathbb D\setminus\operatorname{Crit}(u)$ on which the level sets of $v$ are connected, a $C^1$ function $\rho$
with $\partial_\parallel\rho=0$ has the form $G(v)$.

*Proof.* The first sentence is (2.1); $\hat e_\perp$ is parallel to $\nabla v=i\varphi^2\nabla u$. For $\rho=G(v)$: $\partial_\perp\rho=G'(v)\,\nabla v\cdot\hat e_\perp=G'(v)\varphi^2|\nabla u|$,
so $\operatorname{Re}c=\varphi^2(1+G'(v))$ by (2.1). Converse: $\partial_\parallel\rho=0$ means $\rho$ is constant along the integral curves of $\nabla u$,
which are the level curves of $v$ (since $\nabla v\perp\nabla u$ and $\nabla v\neq0$ on $V$); if these are connected, $\rho$ is a function of $v$,
and $G$ is $C^1$ because $v$ is a submersion on $V$. $\square$

Real amplitudes are the maps whose conjugate is $\tilde v=v+G(v)$: they reparametrize the NPS stream function, keep the NPS gradient
lines as the "vertical" lines of the flat structure, and use only the dangerous component $\operatorname{Re}c$ (Proposition 4).

## 3. The resonant model: pole phase with a radial amplitude (exact)

The only angular mode of a Beltrami coefficient about a point $z_0$ that can produce a non-bi-Lipschitz map at first order is
$e^{2i\theta}$, $\theta=\arg(z-z_0)$ ([A] Remark 3.1). It is the phase $\overline{u_z}/u_z$ of $u=-A\log|z-z_0|$, which is what $u$ looks like
inside a ring near its gap (the pole phase, [P] Remark rem:stretch). The next proposition solves this model exactly for an
arbitrary radial amplitude and shows which real part of the amplitude matters.

**Proposition 4** [proved]. Let $k<1$ and let $\kappa:(0,\infty)\to\mathbb C$ be measurable with $|\kappa|\le k$. Put
$a(t)=\frac{2\kappa(e^t)}{1-\kappa(e^t)}$, $\tau(s)=\int_0^sa(t)\,dt$, and let $c$ be the amplitude parameter, $\kappa=\frac{1-c}{1+\bar c}$ (so
$\operatorname{Re}c>0$; solving $c+\kappa\bar c=1-\kappa$ with its conjugate gives exactly $c=\frac{1-2\kappa+|\kappa|^2}{1-|\kappa|^2}$, hence $\operatorname{Re}c=\frac{|1-\kappa|^2}{1-|\kappa|^2}$). Then:
(a) $\displaystyle a=\frac{1-c}{\operatorname{Re}c}$, so $\displaystyle\operatorname{Re}a=\frac{1-\operatorname{Re}c}{\operatorname{Re}c}=\frac{2(\operatorname{Re}\kappa-|\kappa|^2)}{|1-\kappa|^2}$ and
$\operatorname{Im}a=-\frac{\operatorname{Im}c}{\operatorname{Re}c}$.
(b) $h(z)=z\exp\tau(\log|z|)$ ($z\neq0$), $h(0)=0$, is a $\frac{1+k}{1-k}$-qc homeomorphism of $\mathbb C$ with $\mu_h(z)=\kappa(|z|)\,z/\bar z$ a.e., and
every homeomorphic $W^{1,2}_{\rm loc}$ solution of this equation in $\mathbb C$ is $\alpha h+\beta$.
(c) For $R>0$ the following are equivalent: (i) $\lambda^{-1}h$ is bi-Lipschitz on $D(0,R)$ for some $\lambda>0$; (ii)
$\operatorname{osc}_{(-\infty,\log R)}\operatorname{Re}\tau<\infty$, i.e. $\sup_{s_1<s_2<\log R}\bigl|\int_{s_1}^{s_2}\frac{1-\operatorname{Re}c(e^t)}{\operatorname{Re}c(e^t)}dt\bigr|<\infty$.
Quantitatively, (ii) with oscillation $M$ gives (i) with $L=e^M\frac{1+k}{1-k}$ and $\lambda=e^{\operatorname{Re}\tau(\log R)}$, and (i) with constant $L$ gives $M\le2\log L$.
(d) In particular the imaginary part of $c$ is harmless **exactly**: if $\operatorname{Re}c\equiv1$ then $h$ is $\frac{1+k}{1-k}$-bi-Lipschitz on $\mathbb C$
(a log-spiral), whatever $\operatorname{Im}c$ is. And for constant $\kappa=i\gamma$, $0<|\gamma|<1$: $\operatorname{Re}a=-2\gamma^2/(1+\gamma^2)\neq0$, so $h(z)=z|z|^a$ is
not bi-Lipschitz on any $D(0,R)$, although all truncated first-order sums vanish at the centre:
$\operatorname{Re}B_{A(0;r_1,r_2)}\mu(0)=\operatorname{Re}\bigl(-\frac{i\gamma}\pi\iint_{r_1<|z|<r_2}\frac{dA}{|z|^2}\bigr)=0$ for all $r_1<r_2$.

*Proof.* (a) $1-\kappa=\frac{(1+\bar c)-(1-c)}{1+\bar c}=\frac{2\operatorname{Re}c}{1+\bar c}$, so $\frac{2\kappa}{1-\kappa}=\frac{2(1-c)}{1+\bar c}\cdot\frac{1+\bar c}{2\operatorname{Re}c}=\frac{1-c}{\operatorname{Re}c}$.
The second form of $\operatorname{Re}a$: $\operatorname{Re}\frac{2\kappa}{1-\kappa}=\frac{2\operatorname{Re}(\kappa(1-\bar\kappa))}{|1-\kappa|^2}$. $\operatorname{Re}c>0$ is $|1-c|<|1+c|$, i.e. $|\kappa|<1$.
(b) In the coordinate $\zeta=s+i\vartheta=\log z$ (locally) put $H(\zeta)=\zeta+\tau(\operatorname{Re}\zeta)$. Since $|a|\le\frac{2k}{1-k}$, $\tau$ is Lipschitz, and a.e.
$H_{\bar\zeta}=\frac12(\partial_s+i\partial_\vartheta)H=\frac12\tau'(s)=\frac a2$, $H_\zeta=\frac12(\partial_s-i\partial_\vartheta)H=1+\frac a2$, so $\mu_H=\frac{a}{2+a}=\kappa(e^s)$.
$\operatorname{Re}H=\sigma(s):=s+\operatorname{Re}\tau(s)$ has $\sigma'=1+\operatorname{Re}a=\frac{1-|\kappa|^2}{|1-\kappa|^2}\in[\frac{1-k}{1+k},\frac{1+k}{1-k}]$, so $\sigma$ is a bi-Lipschitz
homeomorphism of $\mathbb R$, and $\operatorname{Im}H=\vartheta+\operatorname{Im}\tau(s)$; hence $H$ is a bi-Lipschitz homeomorphism of $\mathbb C$ with
$H(\zeta+2\pi i)=H(\zeta)+2\pi i$. Therefore $h=\exp\circ H\circ\log$ is a well-defined homeomorphism of $\mathbb C\setminus\{0\}$, with $|h(z)|=e^{\sigma(\log|z|)}$,
which tends to $0$ (resp. $\infty$) as $z\to0$ (resp. $\infty$); so $h$ extends to a homeomorphism of $\mathbb C$. Off $0$, $h$ is locally the composition
of conformal maps with $H$, hence qc with $\mu_h(z)=\mu_H(\log z)\,\overline{(\log)'(z)}/(\log)'(z)=\kappa(|z|)\,z/\bar z$; a single point is removable for
qc homeomorphisms (Lehto–Virtanen, *Quasiconformal mappings in the plane*, Thm. I.8.1 / V.3.1 type removability: a homeomorphism that is $K$-qc off a
point is $K$-qc). Uniqueness: [P, (S2)]: $f\circ h^{-1}$ is a conformal homeomorphism of $\mathbb C$, hence affine.
(c) $h_z=e^{H}H_\zeta\,\zeta_z=\frac hz(1+\frac a2)=\frac{e^{\tau(\log|z|)}}{1-\kappa}$ and $h_{\bar z}=\frac h{\bar z}\cdot\frac a2=\kappa\frac z{\bar z}h_z$. Hence
$|Dh|=\frac{1+|\kappa|}{|1-\kappa|}e^{\operatorname{Re}\tau}\in[1,\tfrac{1+k}{1-k}]\,e^{\operatorname{Re}\tau}$ and $\ell(Dh)=\frac{1-|\kappa|}{|1-\kappa|}e^{\operatorname{Re}\tau}\in[\tfrac{1-k}{1+k},1]\,e^{\operatorname{Re}\tau}$
on $\mathbb C\setminus\{0\}$. (ii)$\Rightarrow$(i): with $\lambda$ as stated, $|D(h/\lambda)|\le e^M\frac{1+k}{1-k}$ and $\ell(D(h/\lambda))\ge e^{-M}\frac{1-k}{1+k}$ a.e. on
$D(0,R)$; a segment in the convex set $D(0,R)$ meets $0$ at most once, so $h/\lambda$ is $L$-Lipschitz there; $h(D(0,R))=D(0,e^{\sigma(\log R)})$ is a disc,
$h^{-1}$ is locally Lipschitz off $0$ with $|D(h^{-1})|=1/\ell(Dh)\circ h^{-1}$ a.e., and the same argument gives the Lipschitz bound for $(h/\lambda)^{-1}$. (i)$\Rightarrow$(ii): with
$h(0)=0$, $L^{-1}|z|\le|h(z)|/\lambda=|z|e^{\operatorname{Re}\tau(\log|z|)}/\lambda\le L|z|$, so $|\operatorname{Re}\tau(s)-\log\lambda|\le\log L$ for $s<\log R$. The integrand
formula is (a).
(d) If $\operatorname{Re}c\equiv1$ then $\operatorname{Re}a\equiv0$, $\operatorname{Re}\tau\equiv0$, and (c) applies with $M=0$, $R=\infty$. For $\kappa\equiv i\gamma$:
$\operatorname{Re}a=2(0-\gamma^2)/(1+\gamma^2)$; $h(z)=z|z|^a$ by (b), and $|h(z)|=|z|^{1+\operatorname{Re}a}$ violates (i). The Beurling sum: $\mu(z)/z^2=i\gamma\,z/(\bar z z^2)=i\gamma/|z|^2$. $\square$

*Reading.* In this model the bi-Lipschitz question is **one real condition per scale**: the log-scale integral of
$(1-\operatorname{Re}c)/\operatorname{Re}c$ must stay bounded. By Proposition 2, $\operatorname{Re}c-\varphi^2=\partial_\perp\rho/|\nabla u|$ is the derivative of
$\rho$ **along the level lines of $u$**, and $\operatorname{Im}c$ (derivative of $\rho$ along the gradient lines) is free. Proposition 4(d) also
shows that the correct criterion is not "bounded first-order Beurling sums": a criterion has to see $\operatorname{Re}\frac{2\kappa}{1-\kappa}$,
which is first order in $\operatorname{Re}\kappa$ but second order in $\operatorname{Im}\kappa$.

## 4. The flux identity and the jump budget

**Proposition 5** [proved]. Let $\sigma\subset\mathbb D\setminus\operatorname{Crit}(u)$ be a $C^1$ arc on which $u$ is constant, oriented by the unit
tangent $\hat e_\perp=i\nabla u/|\nabla u|$, with endpoints $p_0,p_1$, and let $\rho\in C^1$ near $\sigma$. Then
(a) $\displaystyle\int_\sigma|\nabla u|\,ds=\Bigl|\int_\sigma\partial_nu\,ds\Bigr|$ (flat length = flux of $\nabla u$ through $\sigma$), and
$\displaystyle\int_\sigma\varphi^2|\nabla u|\,ds=v(p_1)-v(p_0)$;
(b) $\displaystyle\rho(p_1)-\rho(p_0)=\int_\sigma(\operatorname{Re}c_\rho-\varphi^2)\,|\nabla u|\,ds$;
(c) if $|\nabla\rho|\le\theta|\nabla u|$ on $\sigma$, then $|\rho(p_1)-\rho(p_0)|\le\theta\int_\sigma|\nabla u|ds\le\frac{\theta}{\inf_\sigma\varphi^2}\,(v(p_1)-v(p_0))$;
(d) for every closed curve $\gamma\subset\mathbb D$, $\oint_\gamma d\rho=0$ and $\oint_\gamma dv=0$ (single-valuedness on the simply connected disc).
For $\rho$ only locally Lipschitz, (b)–(c) hold for a.e. level arc in any $C^1$ family of level arcs (Fubini).

*Proof.* (a) On a level arc $\nabla u$ is normal, so $|\nabla u|=|\partial_nu|$, and $\partial_nu$ does not change sign on the connected arc
$\sigma$ (it does not vanish). $\nabla v=i\varphi^2\nabla u$, so $\partial_sv=\nabla v\cdot\hat e_\perp=\varphi^2|\nabla u|$. (b) $\partial_s\rho=\partial_\perp\rho=(\operatorname{Re}c-\varphi^2)|\nabla u|$
by (2.1). (c) $|\partial_\perp\rho|\le|\nabla\rho|$ and (a). (d) $\rho$, $v$ are single-valued functions on $\mathbb D$. $\square$

So along a level arc, the **average of $\operatorname{Re}c-\varphi^2$ for the flux measure $|\nabla u|ds$ is the jump of $\rho$ divided by the
flux**, and the jump that the Lipschitz budget allows is $\theta\times$ flux. The bad quantity of Proposition 4 is controlled by
jumps of $\rho$ across level arcs, the budget for those jumps is the flux, and the only global constraint is (d).

## 5. The test case S8

### 5.1 First-order radial rate about a point [heuristic: first order in the amplitude]
For $\mu=\kappa\nu$, $\nu=\overline{u_z}/u_z$, and a centre $z_0$, the first-order change of the modulus of $h(A(z_0;r_1,r_2))$ is
$-\operatorname{Re}B_{A}\mu(z_0)=\int_{r_1}^{r_2}\Lambda(r)\frac{dr}r$, $\Lambda(r)=\frac1\pi\int_0^{2\pi}\operatorname{Re}\bigl[\kappa\,\nu\,e^{-2i\vartheta}\bigr](z_0+re^{i\vartheta})\,d\vartheta$
(checked on Proposition 4: for constant $\kappa=b$ and $\nu=e^{2i\vartheta}$, $\Lambda=2\operatorname{Re}b=\operatorname{Re}a+O(b^2)$). With $\kappa=\frac{1-c}2+O(|1-c|^2)$
and $\psi:=\arg(\nu e^{-2i\vartheta})$,
$$\Lambda(r)\approx\frac1{2\pi}\int_0^{2\pi}\Bigl[(1-\operatorname{Re}c)\cos\psi+\operatorname{Im}c\,\sin\psi\Bigr]d\vartheta .\tag{5.1}$$
For $u\approx\operatorname{Re}(\alpha\log(z-z_0))$ on a sector, $e^{i\psi}=\bar\alpha/\alpha$: log-type sectors ($\alpha$ real) have $\psi=0$ and see only $1-\operatorname{Re}c$
(jumps of $\rho$ across the level arcs, Proposition 5(b)); arg-type sectors ($\alpha\in i\mathbb R$) have $\psi=\pi$ and see $\operatorname{Re}c-1$ with
the opposite sign; there the level arcs are radial, so the controlling derivative $\partial_\perp\rho=\pm\rho_r$ is the radial one, which
single-valuedness does not constrain. Where $\nu$ oscillates in $\vartheta$ (outside a ring), $\Lambda$ gets no first-order contribution
from slowly varying $c$.

### 5.2 One gap [heuristic, consistent with [A] §7 and [P] Remark rem:single]
Inside a ring with a gap at $z_g$, at scales $\delta/N\ll r\ll\delta$, $u\approx-A\log|z-z_g|+\text{const}$ on the inner half disc (the
resonant half-strip of the NOTE), and the inner arcs $I_r$ are level arcs with flux $\approx\pi A$. By (5.1) and Proposition 5(b),
$$\Lambda_{\rm inner}(r)\approx\tfrac12\bigl(1-\varphi(z_g)^2\bigr)+\frac{[\rho]_{I_r}}{2\pi A}\cdot(\pm1),$$
so the first-order stretch is cancelled iff $[\rho]_{I_r}\approx\mp\pi A(1-\varphi(z_g)^2)$ for all $r$ in the range, with errors whose log-scale sum is
bounded. The choice $\rho=(\varphi(z_g)^{-2}-1)v$ does this (it is the single-point fix). The budget of Proposition 5(c) requires
$\theta\ge(1-\varphi(z_g)^2)(1+o(1))$; so admissible maps with $K\le1+C\|q\|$ and $C$ somewhat larger than the NPS constant have room.
By Proposition 5(d) the jump has to be undone along the outer half circle $O_r$, whose flat length is at least the flux through it,
which equals the flux through $I_r$ up to $O(\|q\|)$ (the $\varphi^2$-flux through the full circle vanishes); and on $O_r$ the phase
oscillates, so the undoing is non-resonant at first order.

### 5.3 Several gaps, sectors and channels, separated rings [heuristic]
- *$k$ gaps on one ring.* The constraint at gap $g$ and scale $r$ links the two points of the ring at distance $r$ from $g$; along the
  ring arc between two gaps, $\rho$ may vary by $\theta\times$(flat length) $\gtrsim\theta A\log(\text{gap distance}/r)$, which exceeds the needed
  jumps except on $O(1)$ scales. No accumulation.
- *A log-type sector of angle $2\pi-\eta$ with a return channel of angle $\eta$* (the extreme case of a narrow exit of the flux). In the
  channel $u\approx+A'\log|z-z_0|$ with $A'\eta\approx A(2\pi-\eta)$ (flux balance), so the channel is **also** log-type, $\psi=0$, and its flat
  width is the returning flux $\approx2\pi A$, not small. With (5.1) and Proposition 5, the total rate is
  $\Lambda\approx(1-\varphi^2)+\frac{[\rho]_{\rm sector}}{2\pi}\bigl(\frac1A+\frac1{A'}\bigr)$ (signs as in 5.2), which vanishes for
  $[\rho]_{\rm sector}=-2\pi(1-\varphi^2)\frac{AA'}{A+A'}=-(1-\varphi^2)\,{\rm Flux}$ (flux balance gives $2\pi\frac{AA'}{A+A'}=A(2\pi-\eta)$): the same budget condition $\theta\ge1-\varphi^2$ as for one gap. So narrowing the exit does not create an obstruction.
- *Separated rings with different $\varphi(z_i)$.* Near ring $i$ take $\rho\approx g_iv+{\rm const}_i$, $g_i=\varphi(z_i)^{-2}-1$; the required jumps are
  $[\rho]_\sigma\approx g_\sigma[v]_\sigma$ on resonant level arcs $\sigma$. Around any loop made of such arcs, $\sum_\sigma[v]_\sigma=0$ (Proposition 5(d)),
  so the mismatch is $\sum_\sigma(g_\sigma-\bar g)[v]_\sigma=O(\|q\|\cdot\operatorname{diam}\cdot\text{flux})$, because $\varphi$ is Lipschitz with constant $O(\|q\|)$. At scale $r$
  the mismatch is $O(\|q\|r)$ times the flux, which is summable over dyadic scales (a Dini sum, as in [B] Proposition P). So the
  "cycle of strips" attempt for a disproof (strips whose required jumps $2\pi m_i$, all of one sign for $\varphi\le1$, should add up around a
  loop) fails: the required jumps are proportional to the jumps of the single-valued function $v$, not to fixed constants.

### 5.4 Where an obstruction could still come from [heuristic]
(i) **Transition zones through clusters of critical points.** Switching from $g_iv$ to $g_jv$ in a zone $T$ costs $|v-v_*|\,|\nabla g|$ with
$|\nabla g|\approx|g_i-g_j|/\operatorname{width}(T)$, and the budget is $\theta|\nabla u|$, which vanishes at critical points; so the switch must avoid critical
points whose $v$-values differ from $v_*$ by more than $\approx\theta|\nabla u|\operatorname{width}(T)/|g_i-g_j|$. A configuration in which every possible transition zone is
crowded with critical points carrying spread-out values of $v$ (rings at all scales and positions, S8 in its strongest form) is the only
first-order candidate I see. (ii) **Second order.** Proposition 4(d): imaginary amplitudes drift at rate $-2(\operatorname{Im}\kappa)^2$; the oscillating
outer halves may produce a homogenized anisotropy of order $|\kappa|^2$ per scale. Both are $O(\|q\|^2)$ per scale and would give
distortion $N^{O(\|q\|^2)}$ unless cancelled. In the radial model they are cancelled exactly by keeping $\operatorname{Re}c=1$ on average (Proposition 4),
which is again a condition on jumps of $\rho$, so I expect them to be absorbable by the same mechanism; not proved.

### 5.5 The real-amplitude class [heuristic]
For real amplitudes $c=\varphi^2(1+G'(v))$ (Proposition 3), $\rho=G(v)$ is constant on gradient lines. In the resonant half-strip of a gap the
gradient lines run along the strip, $v$ is the cross-coordinate, and the requirement of 5.2 becomes
$\frac1{|J_g|}\int_{J_g}\frac{dv}{\varphi(z_g)^2(1+G'(v))}\approx1$ over the $v$-interval $J_g$ of the strip (the harmonic mean of $1+G'$ on $J_g$ must be
$\approx\varphi(z_g)^{-2}$; this is exact in the radial model of Proposition 4 when the amplitude depends only on the cross-coordinate, at first
order otherwise). If two gaps $g,g'$ with $|\varphi(z_g)^2-\varphi(z_{g'})^2|\gg1/\log N$ have strips crossed by the **same** gradient lines with the same
$v$-interval, then no $G$ satisfies both, and the real class fails. Missing to make this rigorous: (1) a solution $F$ of $\Delta F+\lambda F=0$ with
two rings with a gap whose resonant strips lie on one tube of gradient lines (prescribed global topology of the gradient flow of a
polynomial-like $u$); (2) a two-point blow-up that keeps both strips (the far field of one ring rescales the other; one has to use
$u_z\approx e^{s}G_N(\frac{z-z_1}{\delta})G_N(\frac{z-z_2}{\delta})$, in which each ring only multiplies the other by a slowly varying factor); (3) a
homogenization (H-limit) statement for the laminated amplitudes $G'(v)$ under blow-up, since $G'$ need not converge a.e. I did not
complete any of (1)–(3).

### 5.6 The exact modulus inequality and why circle-based criteria cannot finish the job [proved]
Write $K^T_\mu(z,z_0)=\frac{|1-\mu(z)\,\overline{(z-z_0)}/(z-z_0)|^2}{1-|\mu(z)|^2}$ and $\langle f\rangle(t)=\frac1{2\pi}\int_0^{2\pi}f(z_0+te^{i\vartheta})d\vartheta$.

**Proposition 6** [proved]. (a) If $f$ is qc on $A=A(z_0;r,R)$ with coefficient $\mu$, then $\operatorname{mod}f(A)\ge\int_r^R\frac{dt}{t\,\langle K^T_\mu(\cdot,z_0)\rangle(t)}\ge\log\frac Rr-\int_r^R(\langle K^T_\mu\rangle-1)\frac{dt}t$,
with equality in the first inequality in the pole model of Proposition 4 (centre $0$, where $K^T=\operatorname{Re}c$).
(b) For an admissible coefficient $\mu=\kappa\nu$ and $e^{i\psi}=\nu\,\overline{(z-z_0)}/(z-z_0)$: $K^T=\frac{|1+\bar c-(1-c)e^{i\psi}|^2}{4\operatorname{Re}c}$; it equals $\operatorname{Re}c$ for $\psi=0$
(log-type) and $\frac{1+(\operatorname{Im}c)^2}{\operatorname{Re}c}$ for $\psi=\pi$ (arg-type), and $K^T-1=(\operatorname{Re}c-1)\cos\psi-\operatorname{Im}c\sin\psi+O(|1-c|^2)$, so $-\langle K^T-1\rangle$ is the first-order rate (5.1).
(c) (one-sided reduction) Let $h:\mathbb D\to\mathbb D$ be a $K$-qc homeomorphism. If $\operatorname{mod}h(A(z_0;r,\frac14))\ge\log\frac1{4r}-M$ for all $z_0\in\frac12\mathbb D$, $0<r<\frac14$, then
$|h(z)-h(z_0)|\le8H_Ke^M|z-z_0|$ for $z_0\in\frac12\mathbb D$, $z\in\mathbb D$; conversely an $L$-Lipschitz bound on $\frac34\mathbb D$ gives such an $M=M(K,L)$.
(d) (second-order loss) If $|\mu|\le k<1$ and $|\mu|\ge\varepsilon$ on a set of positive measure, then
$\sup_{z_0}\int_r^{R}(\langle K^T_\mu(\cdot,z_0)\rangle-1)\frac{dt}t\to\infty$ as $r\to0$ for suitable fixed $R$. Hence the sufficient condition "(a) with bounded
right-hand integral at all centres and scales" holds only for conformal maps; e.g. for $h(z)=z+\varepsilon\bar z$ it gives $\operatorname{mod}\ge\frac{1-\varepsilon^2}{1+\varepsilon^2}\log\frac Rr$
while the truth is $\log\frac Rr+O_\varepsilon(1)$.

*Proof.* (a) Length–area. For a.e. $t$, $f$ is absolutely continuous on $C_t=\{|z-z_0|=t\}$, with $\partial_\vartheta f=it(f_ze^{i\vartheta}-f_{\bar z}e^{-i\vartheta})$, so
$|\partial_\vartheta f|^2=t^2J_fK^T_\mu$. Let $\varrho\ge0$ be Borel on $f(A)$ with $\int_{f(C_t)}\varrho|dw|\ge1$. Cauchy–Schwarz:
$1\le\bigl(\int\varrho(f)|\partial_\vartheta f|d\vartheta\bigr)^2\le\int\varrho(f)^2J_f\,t\,d\vartheta\cdot2\pi t\langle K^T\rangle(t)$. Dividing and integrating in $t$:
$\iint_{f(A)}\varrho^2\ge\iint_A\varrho(f)^2J_f\ge\frac1{2\pi}\int_r^R\frac{dt}{t\langle K^T\rangle}$. So the modulus of $\{f(C_t)\}$ is $\ge$ that; it is $\le$ the modulus of all
curves separating the boundary components of $f(A)$, which is $\operatorname{mod}f(A)/2\pi$. The second inequality is $1/x\ge2-x$. Equality in the model:
$\operatorname{mod}h(A)=\sigma(\log R)-\sigma(\log r)=\int dt/(t\operatorname{Re}c)$ by Proposition 4(b). (b) With $\kappa=\frac{1-c}{1+\bar c}$: $1-|\kappa|^2=\frac{4\operatorname{Re}c}{|1+c|^2}$ and
$|1-\kappa e^{i\psi}|^2=\frac{|1+\bar c-(1-c)e^{i\psi}|^2}{|1+c|^2}$; substitute $\psi=0,\pi$ and expand at $c=1$. (c) Let $a(t),b(t)$ be the max and min of $|h-h(z_0)|$ on $C_t$.
(T4) [extend $h$ by reflection, $h(1/\bar z)=1/\overline{h(z)}$, to a $K$-qc map of $\mathbb C$ fixing $0$; $K$-qc maps of $\mathbb C$ are $\eta_K$-quasisymmetric,
Astala–Iwaniec–Martin, *Elliptic PDE and quasiconformal mappings in the plane*, Princeton 2009, §3.5; theorem number not
re-checked]: $a(t)\le H_Kb(t)$, $H_K=\eta_K(1)$. The ring $h(A)$ lies in $A(h(z_0);b(r),a(\frac14))$ and separates its
boundary circles, so $\log\frac{a(1/4)}{b(r)}\ge\operatorname{mod}h(A)\ge\log\frac1{4r}-M$; with $a(\frac14)\le2$: $|h(z)-h(z_0)|\le a(r)\le H_Kb(r)\le8H_Ke^Mr$ on $C_r$; for
$|z-z_0|>\frac14$ use $|h(z)-h(z_0)|\le2$. The converse: $h(A)\supset A(h(z_0);a(r),b(\frac14))$ and $b(\frac14)\ge c_K>0$ (normal-family compactness of $K$-qc self-maps of $\mathbb D$ fixing $0$), $a(r)\le Lr$.
(d) For fixed $z$, the mean of $K^T_\mu(z,z_0)-1$ over directions of $z-z_0$ is $\frac{1+|\mu|^2}{1-|\mu|^2}-1=\frac{2|\mu|^2}{1-|\mu|^2}$. By Fubini, the mean over $z_0\in D(p,s)$
of $\int_r^R(\langle K^T\rangle-1)\frac{dt}t$ is $\ge\bigl[\frac1{\pi s^2}\iint_{D(p,s-R)}2|\mu|^2-C_kR/s\bigr]\log\frac Rr$ (the boundary layer of width $R$ costs at most
$C_kR/s$ per unit of $\log$, since $K^T-1\ge-2|\mu|$). Take $p$ a density point of $\{|\mu|\ge\varepsilon\}$, $s$ small and $R=\eta s$ with $\eta$ small. $\square$

*Consequence.* The first-order analysis of §5 is precisely the analysis of $\langle K^T\rangle-1$, and (a)+(c) turn it into a **rigorous**
one-sided bound **except** for the term $O(|1-c|^2)$, which (d) shows is not summable over scales for any non-conformal map.
So no proof of (Q2-int) can use round circles as test curves at all scales: below the scale on which $\mu$ varies, the
test curves must be adapted to the local affine part of $h$. This rules out the Teichmüller–Wittich–Belinskii / Reich–Walczak /
ring-$Q$ type arguments as stated (NOTE §5 already lists these inequalities as insufficient, losing $1+O(|\mu|^2)$ per scale;
(d) makes that remark precise), and it says what the nonlinear step must do.

## 6. The smallest missing lemma

Everything above reduces the one-sided target to the following statement, which I could neither prove nor refute.

**(ML) Multiscale patching lemma.** There are $\varepsilon_0,C,M$ with the following property. For $\|q\|\le\varepsilon_0$, $F\neq0$, and $u,v,\varphi$ as in (T1),
there is a real locally Lipschitz $\rho$ on $\mathbb D$ with $|\nabla\rho|\le C\|q\||\nabla u|$ a.e. such that, for $\mu=\mu_\rho$ (Propositions 1–2) and every
$z_0\in\frac12\mathbb D$, $0<r<\frac14$, the solution $h$ of $\mu_h=\mu$ ($h(\mathbb D)=\mathbb D$, $h(0)=0$) satisfies $\operatorname{mod}h(A(z_0;r,\tfrac14))\ge\log\frac1{4r}-M$.

By Proposition 6(c), (ML) gives the one-sided form of (Q2-int) with $L=8H_Ke^M$, $K=1+O(\|q\|)$. It splits in two:
- **(ML1, first order)** $\rho$ can be chosen with $\sup_{z_0,r}\int_r^{1/4}(\langle K^T_{\mu_\rho}\rangle-1)_{\rm lin}\frac{dt}t\le M_1$, where $(\cdot)_{\rm lin}=(\operatorname{Re}c-1)\cos\psi-\operatorname{Im}c\sin\psi$.
- **(ML2, nonlinear)** a modulus lower bound of the type of Proposition 6(a) whose error is $O(|1-c|^2)$ only on scale windows where
  $\mu$ is far from locally constant (counted with the Dini-type weights of [B] Proposition P), not on all scales.

*Evidence for.* (i) Proposition 4: in the pole model the exact criterion is (ML1) with $\operatorname{Im}c$ dropping out, and it is satisfiable
($\rho=(\varphi(z_g)^{-2}-1)v$ near each gap). (ii) Proposition 5 and §5.2–5.3: the jumps that (ML1) requires are $\approx(1-\varphi^2)\times$flux, inside
the budget, and they are proportional to jumps of the single-valued $v$, so loops impose no first-order obstruction; the mismatch
from varying $\varphi$ is $O(\|q\|r)$ per scale, which is Dini-summable. (iii) Narrow exits, several gaps per ring and separated rings
(§5.3) all pass. (iv) The global choice $\rho=(\varphi^{-2}-1)(v-v_*)$ gives $\operatorname{Re}c=1+(v-v_*)\partial_\perp(\varphi^{-2})/|\nabla u|$, i.e. (ML1) everywhere except
near critical points with $v\neq v_*$.

*Evidence against.* (i) §5.4(i): the budget $\theta|\nabla u|$ vanishes at critical points, so the patches $(\varphi^{-2}-1)(v-v_j)$ must be glued in
zones that avoid critical points with spread-out values of $v$; S8 with rings at all positions and scales may leave no such zones
(no counterexample built). (ii) Proposition 6(d): the second-order term has a sign in the mean, so (ML2) needs genuine
cancellation; Proposition 4(d) shows the second-order drift is real ($-2\gamma^2/(1+\gamma^2)$ per log-scale for imaginary amplitudes).
(iii) §5.5: the real-amplitude class (which contains NPS and the single-point fix) probably fails (ML1) for two gaps on one tube of
gradient lines with different $\varphi$; a full proof of (ML) must use genuinely complex amplitudes.

## 7. Novelty remarks
- Propositions 1–2 (all admissible amplitudes parametrized by one real function $\rho$, with $K$ controlled by the flat-Lipschitz
  constant of $\rho$) are equivalent to the structure theorem [P, Theorem D] and close in spirit to the weighted-divergence
  reformulation and the holomorphic correction of [A] §7; the real form and the split $\operatorname{Re}c\leftrightarrow\partial_\perp\rho$,
  $\operatorname{Im}c\leftrightarrow\partial_\parallel\rho$ are not written in [A], [B], [P]. I do not know them from the literature.
- Proposition 4 is an elementary exact computation (radial stretch–spiral maps are classical; see Reich–Walczak, Trans. AMS 117
  (1965), for the related modulus inequalities). What is new here is the identification $\operatorname{Re}a=(1-\operatorname{Re}c)/\operatorname{Re}c$, i.e. that in the resonant
  mode only the level-line derivative of $\rho$ matters, and the counterexample to a first-order criterion.
- Proposition 6(a) is the classical ring-$Q$ / Reich–Walczak lower bound (re-proved here) and (c) is standard. The second-order
  loss is already recorded informally in NOTE §5; what (d) adds is the mean-over-centres identity, which shows that the
  circle-based sufficient condition holds only for conformal maps. (b) is a direct computation.
- Proposition 5 is elementary.

## 8. Ledger

| # | Statement | Status |
|---|---|---|
| C-1 | Prop 1: admissible amplitudes $\leftrightarrow$ real $\rho$, $c_\rho=\varphi^2-i\nabla\rho/\nabla u$ | [proved] |
| C-2 | Prop 2: $\operatorname{Re}c=\varphi^2+\partial_\perp\rho/\lvert\nabla u\rvert$, $\operatorname{Im}c=-\partial_\parallel\rho/\lvert\nabla u\rvert$; $K\le1+C\lVert q\rVert$ $\Leftrightarrow$ $\rho$ is $O(\lVert q\rVert)$-Lipschitz for $d_u$ | [proved] |
| C-3 | Prop 3: real amplitudes $\Leftrightarrow\rho=G(v)$; contains NPS and the single-point fix | [proved] |
| C-4 | Prop 4: pole model exact; bi-Lipschitz $\Leftrightarrow$ bounded log-integral of $(1-\operatorname{Re}c)/\operatorname{Re}c$; $\operatorname{Im}c$ harmless; first-order criterion false | [proved] |
| C-5 | Prop 5: flux identity, jump budget $\theta\times$flux, single-valuedness | [proved] |
| C-6 | Prop 6: modulus lower bound via $\langle K^T\rangle$; one-sided reduction; second-order loss rules out circle-based proofs | [proved] (uses (T4), cited) |
| C-7 | S8, one gap / $k$ gaps / sector+channel / separated rings: no first-order obstruction | [heuristic] |
| C-8 | Real-amplitude class fails for two gaps on one gradient tube | [heuristic]; (1)–(3) of §5.5 missing |
| C-9 | (B) negative direction: cycle-of-strips obstruction | [failed] (jumps are proportional to jumps of $v$) |
| C-10 | (A) positive direction for S8 / (Q2-int) | [conditional on (ML)] |
| C-11 | Numerics | none run |

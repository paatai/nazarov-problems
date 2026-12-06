# Constructor A — energy-chain (W001-Q7): invariant regions / comparison — first pass

Independent first pass (only `NOTE.md` and `ROLES.md` were read; code in `code_A/`). Every claim is tagged.
Nothing here is "proved" in the protocol sense until audited; **[proved]** below means "full proof written here, awaiting audit".

## 0. Summary

| # | Claim | Tag |
|---|-------|-----|
| T1 | Global well-posedness in $\ell^\infty$, positivity, and $\sup_j u_j(t)\le\Lambda(t)\le 6.62(1+t)$; also $\le 1/(1-t)$ for $t<1$; $\Lambda(t)=6.1277\,t+o(t)$ | [proved] (§1) |
| T2 | The uniform bound would follow from the **bounded-excess lemma ML1** with $C=\sqrt{1+K}$, or from its finite-horizon form ML2 with $C=\sqrt{1+K}\,\Lambda(\sqrt{1+K}\,T_0)$ | [proved] reductions (§4); ML2 itself is **false** numerically (§4) |
| N1 | Front from level 1 into 0 peaks at $1.40068$ (and scales: a long plateau at level $L$ peaks at $1.40068L$) | [numerical] |
| N2 | Adversarial search (binary data, bang-bang $f$): $\sup u\ge 1.44477$; no growth | [numerical] |
| N3 | The windowed excess energy $\mathcal S_1(t)=\sup_{i\le j}\sum_{k=i}^j(u_k^2-1)$ never exceeded $1.4823$ (adversarial) | [numerical] |
| F1 | Box regions, sublevel sets $\{\mathcal S_\beta\le K\}$: not forward invariant | [proved] (§2.1) |
| F2 | Triple-window regions $\{u_j\le G(u_{j-1},u_{j+1})\}$: the computed closure ($\max G\approx2.12$) is **not** invariant (explicit admissible configuration reaches $2.5212$); a consistent upwind computation of the minimal closure runs away | [numerical] / [failed] (§2.2–2.3) |
| H1 | Mechanism behind F2: a window of width $r$ cannot tell a high plateau (longer than $r$) from an equilibrium; fronts from plateaus at level $L$ overshoot to $1.4007L$, so local window regions tend to run away | heuristic, supported by F2 |

**Bottom line.** No uniform bound proved. Proved: global existence with a linear-in-time bound (T1). The invariant-region mechanism I was assigned (local coupling of neighbouring coordinates) fails numerically for the natural triple-window class, and the failure has a structural cause (H1). The smallest missing lemma I can isolate is **ML1** (bounded windowed excess energy; non-local, so it rules out high plateaus). With the numerically observed $K\approx1.4823$ it would give $C=\sqrt{2.4823}\approx1.576$.

## 1. Theorem 1 (well-posedness, positivity, linear-in-time bound) [proved]

**Setting.** $f:[0,\infty)\to[0,1]$ measurable; $u(0)\in[0,1]^{\mathbb N_0}$. Put $u_{-1}:=\sqrt{f}$, so all equations read
$u_j'=u_{j-1}^2-u_ju_{j+1}$ ($j\ge0$). A *solution on $[0,T)$* is a family of absolutely continuous $u_j$ with
$\sup_{j,\,t\le T'}|u_j(t)|<\infty$ for every $T'<T$ and the equations holding a.e. Write $\|v\|=\sup_j|v_j|$.

Fluxes: $\Pi_{-1}:=f u_0$, $\Pi_k:=u_k^2u_{k+1}$ ($k\ge0$). Then a.e., for every $k\ge0$,
$$\tfrac12 (u_k^2)'=u_k u_{k-1}^2-u_k^2u_{k+1}=\Pi_{k-1}-\Pi_k. \tag{1.1}$$

**Theorem 1.** There is a unique global solution. It satisfies $u_j(t)\ge0$, and for every $t\ge0$
$$\sup_j u_j(t)\le \Lambda(t):=\inf\Big\{\kappa^{-1/2}\tan\big(\arctan\sqrt{1+\kappa}+\sqrt\kappa\,t\big):\ \kappa>0,\ \arctan\sqrt{1+\kappa}+\sqrt\kappa\,t<\tfrac\pi2\Big\}.$$
In particular $\sup_j u_j(t)\le 6.62\,(1+t)$ for all $t\ge0$, and $\sup_ju_j(t)\le 1/(1-t)$ for $t<1$.
Moreover $\Lambda(t)/t\to\min_{0<s<\pi/4}\tan(s+\pi/4)/s=6.12767\ldots$, attained at $s$ with $2s=\cos 2s$ ($s=0.36954\ldots$).

*Proof.*

**Step 1 (local existence and uniqueness).** Let $R\ge\max(1,\|u(0)\|)$ and $\tau:=1/(9R)$. On
$B=\{v\in C([0,\tau];\ell^\infty):\sup_t\|v(t)-u(0)\|\le R\}$ (complete for the sup-norm) define
$(\mathcal Tv)_j(t)=u_j(0)+\int_0^tF_j(s,v(s))\,ds$ with $F_0(s,v)=f(s)-v_0v_1$, $F_j(s,v)=v_{j-1}^2-v_jv_{j+1}$ ($j\ge1$).
The integrands are measurable (only $f$ is merely measurable) and, since $\|v(s)\|\le2R$ and $f\le1\le R^2$, $|F_j|\le 9R^2$.
So every $(\mathcal Tv)_j$ is $9R^2$-Lipschitz in $t$ uniformly in $j$; hence $\mathcal Tv\in C([0,\tau];\ell^\infty)$ and
$\|\mathcal Tv(t)-u(0)\|\le 9R^2\tau= R$. Also $|F_j(s,v)-F_j(s,w)|\le|v_{j-1}^2-w_{j-1}^2|+|v_jv_{j+1}-w_jw_{j+1}|\le 8R\|v-w\|$,
so $\mathcal T$ is a contraction with constant $8R\tau=8/9$. Its fixed point is a solution on $[0,\tau]$. Any solution in the above
sense is a fixed point of the corresponding map on a short interval, so (Gronwall with the same Lipschitz constant) solutions
are unique. Restarting gives a maximal solution on $[0,T^*)$. If $T^*<\infty$ and $\|u(t)\|\le R'$ on $[0,T^*)$, restarting at
$T^*-1/(18\max(1,R'))$ extends the solution past $T^*$. Hence $T^*<\infty$ forces $\sup_{t<T^*}\|u(t)\|=\infty$.

**Step 2 (positivity).** Fix $j\ge0$ and let $m(t)=\exp\int_0^tu_{j+1}$ (absolutely continuous, positive). By the equation,
$(m u_j)'=m\,u_{j-1}^2\ge0$ a.e. (for $j=0$: $u_{-1}^2=f\ge0$). So $m(t)u_j(t)\ge u_j(0)\ge0$. No sign of $u_{j+1}$ is used.

**Step 3 (backward-weighted local energies).** Fix $\theta\in(0,1)$, $\kappa:=(1-\theta)/\theta$, and
$E_j(t):=\sum_{k=0}^j\theta^{j-k}u_k(t)^2$. Summing (1.1) with weights and re-indexing:
$$\tfrac12E_j'=\theta^j f u_0-\Pi_j+(1-\theta)\sum_{m=0}^{j-1}\theta^{j-1-m}\Pi_m\qquad\text{a.e.} \tag{1.2}$$
Let $Y(t)=\sup_jE_j(t)\le\|u(t)\|^2/(1-\theta)$. Then $u_k^2\le E_k\le Y$, so $\|u(t)\|\le\sqrt{Y(t)}$. On compact subintervals of
$[0,T^*)$ the $E_j$ are Lipschitz uniformly in $j$ (by (1.2) and $\sum_{m<j}\theta^{j-1-m}\le(1-\theta)^{-1}$: $|E_j'|\le 2\|u\|+4\|u\|^3$), so $Y$ is continuous.
By Step 2, $\Pi_j\ge0$. Also $\Pi_m\le\sqrt Y\,u_m^2$, $fu_0\le\sqrt Y$, and $\sum_{m<j}\theta^{j-m}u_m^2=E_j-u_j^2\le E_j$. So
$$E_j'\le 2\sqrt Y+2\kappa\sqrt Y\,E_j\qquad\text{a.e., for every }j. \tag{1.3}$$

**Step 4 (comparison).** Let $z_0>\sqrt{Y(0)}$ and $z(t)=\kappa^{-1/2}\tan(\alpha_0+\sqrt\kappa\,t)$ with $\tan\alpha_0=\sqrt\kappa z_0$.
This solves $z'=1+\kappa z^2$ on $[0,T_z)$, $T_z=(\pi/2-\alpha_0)/\sqrt\kappa$. Put $w=z^2$, so $w'=2z+2\kappa zw$.
Claim: $Y<w$ on $[0,\min(T^*,T_z))$. Let $t_1$ be the supremum of times $t$ with $Y<w$ on $[0,t]$ (positive, since $Y(0)<w(0)$ and $Y$ is continuous).
Suppose $t_1<\min(T^*,T_z)$. On $[0,t_1]$ we have $\sqrt Y\le z$, so by (1.3), $(E_j-w)'\le2\kappa z\,(E_j-w)$. Hence
$E_j(t)-w(t)\le(E_j(0)-w(0))e^{2\kappa\int_0^tz}\le-(z_0^2-Y(0))$ for all $j$, so $Y(t_1)\le w(t_1)-(z_0^2-Y(0))<w(t_1)$, and by continuity
$Y<w$ slightly beyond $t_1$, a contradiction.

**Step 5 (constants).** For data in $[0,1]$, $E_j(0)\le\sum_{i\ge0}\theta^i=1/(1-\theta)$, so $Y(0)\le 1/(1-\theta)$. Let $z_0\downarrow(1-\theta)^{-1/2}$.
Then $\sqrt\kappa z_0\to\theta^{-1/2}=\sqrt{1+\kappa}$. Thus for every $\kappa>0$ and every $t<\min(T^*,T_z)$,
$\|u(t)\|\le\kappa^{-1/2}\tan(\arctan\sqrt{1+\kappa}+\sqrt\kappa\,t)$, and $\|u\|$ is bounded on $[0,t]$. Given any $t_1$, choose $\kappa$ so small that
$T_z>t_1$; then $T^*>t_1$ by Step 1. So $T^*=\infty$ and $\sup_ju_j(t)\le\Lambda(t)$.
Explicit choice: $\kappa=(3(1+t))^{-2}\le1/9$ gives an angle $<\arctan\sqrt{10/9}+1/3=1.145059\ldots<\pi/2$. Hence
$\Lambda(t)\le3(1+t)\tan(1.145060)=6.6156\,(1+t)$ (computed with 30-digit arithmetic, `code_A/growth_const.py`).
Asymptotics: $\arctan\sqrt{1+\kappa}>\pi/4$, so $\Lambda(t)\ge t\min_s\tan(s+\pi/4)/s$. The matching upper bound comes from $\kappa=(s_*/t)^2$ with $t\to\infty$.
Bound $1/(1-t)$: $\bar M(t):=\max(1,\|u(t)\|)$ satisfies $u_j(t)\le u_j(0)+\int_0^tu_{j-1}^2\le1+\int_0^t\bar M^2$ (using $f\le1\le\bar M^2$ for $j=0$).
By comparison, $\bar M\le1/(1-t)$. $\square$

**Corollary 1.1 (scaling) [proved].** $v(t)=\lambda u(\lambda t)$ solves the chain with forcing $\lambda^2f(\lambda t)$. Hence if
$\|u(0)\|\le R$ with $R\ge1$ (and $0\le f\le1$), then $\|u(s)\|\le R\,\Lambda(Rs)$ for all $s\ge0$. (Apply T1 to $v$ with $\lambda=1/R$.)

**Corollary 1.2 [proved].** For $0\le i\le j$: $\frac{d}{dt}\sum_{k=i}^ju_k^2=2\Pi_{i-1}-2\Pi_j\le2\Lambda^3$. So
$\mathcal S_1(t):=\sup_{0\le i\le j}\sum_{k=i}^j(u_k(t)^2-1)\le2\int_0^t\Lambda(s)^3ds<\infty$ (finite but polynomially growing).

Remarks. (i) The proof uses positivity: $\Pi_j\ge0$ is what allows dropping $-\Pi_j$ in (1.2). (ii) The gap between T1 and a uniform
bound is exactly the inflow term $(1-\theta)\sum\theta^{j-1-m}\Pi_m$. It is cubic in the amplitude, while $E_j$ is quadratic.
(Heuristic, not proved: other decaying backward weights lead to the same Riccati structure.)

## 2. Failed routes for the invariant-region mechanism

### 2.1 Simple sets [proved]
- **Boxes.** $\{u_j\le M\ \forall j\}$ is not invariant: at $u=(\ldots,M,M,0,\ldots)$ with $u_j=u_{j-1}=M$, $u_{j+1}=0$, we get $u_j'=M^2>0$. (Already in NOTE §5.)
- **Excess sublevel sets.** For $\beta>0$, $K\ge0$ let $\mathcal S_\beta(u)=\sup_{0\le i\le j}\sum_{k=i}^j(u_k^2-\beta^2)$. Then $\{\mathcal S_\beta\le K\}$ is
  not forward invariant. Take $u=(x,A,0,0,\ldots)$ with $0<x\le\beta$ and $A^2=\beta^2+K$. Every window has value $\le K$
  (sites $\ne1$ contribute $\le0$), and $[1,1]$ has value $K$. Along the solution, $\frac{d}{dt}(u_1^2-\beta^2)=2u_1(u_0^2-u_1u_2)=2x^2A>0$ at $t=0$.
  So $\mathcal S_\beta(u(t))\ge u_1(t)^2-\beta^2>K$ for small $t>0$. Consequence: the excess functional (§4) must be supplemented, e.g. by end corrections.
- **Mixed-monotone / order comparison.** The vector field is not cooperative in any orthant order: $\partial_{u_{j+1}}u_j'=-u_j\le0$ and
  $\partial_{u_j}u_{j+1}'=2u_j\ge0$, so the cycle $j\to j+1\to j$ has negative sign. Kamke comparison does not apply. In the mixed-monotone
  doubling system started from $[0,1]^{\mathbb N}$ (with $f$ ranging over $[0,1]$), the lower solution is $\ell\equiv0$ and the upper solution solves
  $U_j'=U_{j-1}^2$, which blows up in finite time. So this route is useless.

### 2.2 Triple-window class: setting [framework; invariance criterion only sketched]
$R_G=\{u:\ u_0\le G_0(u_1),\ u_j\le G(u_{j-1},u_{j+1})\ (j\ge1)\}$ with $G\ge1$ on $[0,1]^2$, $G_0\ge1$ on $[0,1]$ (so the data cube is inside).
At a boundary window $(a,b,c,d,e)=(u_{j-2},\dots,u_{j+2})$ with $c=G(b,d)$, tangency requires
$$D:=(b^2-cd)-G_b(b,d)(a^2-bc)-G_d(b,d)(c^2-de)\le0$$
for all *admissible* $a,e$, i.e. those with $b\le G(a,c)$ and $d\le G(c,e)$. At $j=1$, $a=\sqrt f\in[0,1]$ is free; at $j=0$ the condition is
$(1-u_0u_1)-G_0'(u_1)(u_0^2-u_1u_2)\le0$. Sufficiency for the infinite chain needs a strict margin plus a uniform "first exit time" argument
(or a Bouligand-tangency theorem). I only sketched this; it is moot given 2.3. Structural facts:
- [proved, trivial] Intersections of invariant regions are invariant. The unforced chain is invariant under $u\mapsto\lambda u(\lambda\cdot)$.
  If an unforced invariant region of this class is bounded and contains the cube $[0,\epsilon]^{\mathbb Z}$, scaling gives $C=\max G/\epsilon$.
- [sketch] The minimal region of the class is the limit of the monotone iteration "raise $G$ wherever $D>0$", started from $G\equiv1$.
  Every invariant region of the class lies above every iterate. The numerical schemes below discretize this iteration.

### 2.3 Triple-window class: numerics [numerical] → route [failed]
1. **Semi-Lagrangian closure** (`hj_triple.py`, `hj2.py`, `hj_forced.py`). Unforced: grid 51 diverges, 101 gives $\approx2.0$–$2.08$, 201 gives $\approx2.10$.
   Forced (with $G_0$): $\max G=2.11709$ at $(b,d)=(1.55,1.10)$, $\max G_0=1.34153$ (`hjf_101.npz`). The per-cell gradient checker
   (`check_forced.py`) finds positive $D$ (median $0.089$ on realisable cells, isolated cliffs with $D$ up to $10^2$). So the computed $G$ is not a
   valid region.
2. **Plateau test (decisive)** (`plateau_test.py`). The forced SL region contains the configuration
   *ramp $0.5,0.8,\dots$ → 120 sites at level $L$ → $0.6$ → zeros* for $L=1.5,1.7,1.8$ (constraint slack $-0.32,-0.19,-0.018$). Integrating the
   true chain ($f\equiv1$ or $f\equiv0$) gives $\max u=2.1010,\ 2.3812,\ 2.5212$, i.e. exactly $1.4007L$. For $L\ge1.6$ this exceeds
   $\max G=2.1171$. So the region is **not invariant**, by an explicit configuration.
3. **Monotone upwind closure** (`hj_up.py`; one-sided differences, inflow boundaries $b=0$, $d=0$ excluded, unrealisable nodes extended).
   It runs away at grids $61$ and $121$. $\max G$ = 1.34, 1.59, 1.86, 2.16, 2.45, 2.75 at $t$ = 0.74, 1.33, 1.82, 2.21, 2.51, 2.75, and reaches the box
   $[0,3]^2$ at $t\approx2.9$–$3.1$. At that point $G(L,L)\ge L$ for all $L\lesssim2.8\approx\max G$. In other words, the closure contains plateaus almost
   at its own maximum, and by item 2 those must overshoot by the factor $1.4007$. That is a runaway.

**Proposition H1 (plateau obstruction) [conditional on N1 for long plateaus].** If $R_G$ is invariant and contains, for some $L$, arbitrarily
long plateaus $(L,\dots,L)$ joined on both sides by admissible ramps (down to the zero state on the right), then $\sup G\ge1.4007L$.
*Reason:* by exact scaling, the long-plateau front is the $L$-dilate of the level-1 front, whose peak is N1. Numerically the peak does not depend
on the ramp (item 2). So a bounded triple region must have $G(L,L)<L$ (or no admissible descent) for
every $L>\sup G/1.4007$. The computed closures violate this. Window regions of any fixed width $r$ face the same issue: a plateau longer than $r$
is locally indistinguishable from the equilibrium $u\equiv L$. Only non-local quantities (sums over unbounded windows) can exclude it.
This motivates §4.

Other routes examined in the first pass, all negative [failed, analytic sketches only, not written as proofs]: pair regions $u_j\le g(u_{j+1})$ and
$u_j\le g(u_{j-1})$; linear functionals; fixed-weight energies (they only give T1-type Riccati bounds); traveling-wave supersolutions (no
order comparison, see 2.1).

## 3. Numerical facts on the true dynamics [numerical]
Code: numba RK4 (`chain.py`), $dt=0.02$ in searches and $0.005$–$0.01$ for front/plateau runs, chain long enough that the far end is never reached. NOTE warns that the
closure $u_{N+1}=0$ fakes growth at the end; reported maxima are in the interior.
- **Traveling front** ($f\equiv1$, data $0$): peak $1.40068$. The window at the peak is $(0.889,1.099,1.4007,0.861,0.122)$. Over a period:
  $\max u_ju_{j+1}=1.6468$, max flux $2.1125$, and excess $\max\mathcal S_1=1.3036$ (`tw_profile.py`).
- **Front into a constant state $b$** (`tw_b.py`): peak $1.40068$ ($b=0$), $1.29926$ ($0.1$), $1.21937$ ($0.2$), $1.15618$ ($0.3$), $1.10629$ ($0.4$),
  $1.06733$ ($0.5$), $1.03774$ ($0.6$), $1.00442$ ($0.8$), $1.00064$ ($0.9$). The peak decreases with the state ahead.
- **Adversarial search.** Greedy flips over 30 binary data sites × 20 forcing blocks ($T=40$): $1.44477$ at $t=5.12$, site 10
  (profile $\dots,0.9156,1.118,1.4448,0.8741,0.2809,\dots$). CMA-ES: $1.423$. Adjoint ascent: $1.364$. Consistent with the Killer's
  $1.4461429$ in the NOTE ledger. Maxima occur once, near the boundary, then decay.
- **Excess energy** (`excess.py`, greedy, 30 restarts each, two independent runs with $T=40$ and $T=80$): $\max_t\mathcal S_1(t)=1.48225$ in both. It is attained by the same
  data family as the max of $u$, and the forcing pattern is irrelevant. For baseline $\beta=1.2$: $\max_t\mathcal S_{1.2}=0.6474$.

## 4. The missing lemma

**ML1 (bounded windowed excess).** There is $K<\infty$ such that for every measurable $f\in[0,1]$, every data in $[0,1]$, and all $t\ge0$, $0\le i\le j$:
$\sum_{k=i}^j(u_k(t)^2-1)\le K$.

*Reduction [proved].* Take $i=j$: $u_j^2\le1+K$, so $C=\sqrt{1+K}$. Numerically $K\approx1.4823$, which gives $C\approx1.576$ (true sup $\approx1.446$).

**ML2 (finite-horizon return form).** There are $K,T_0\ge\tau_0>0$ such that every solution (any $f\in[0,1]$) with $\mathcal S_1(u(0))\le K$
has $\mathcal S_1(u(\tau))\le K$ for some $\tau\in[\tau_0,T_0]$.

*Reduction [proved].* Time translates solve the same system with forcing in $[0,1]$, and data in $[0,1]$ have $\mathcal S_1=0$. So there are
times $0=t_0<t_1<\dots$ with $t_{n+1}-t_n\in[\tau_0,T_0]$ (so $t_n\to\infty$) and $\mathcal S_1(u(t_n))\le K$. Hence $0\le u(t_n)\le R:=\sqrt{1+K}$.
Corollary 1.1, applied to the solution restarted at $t_n$, gives $\sup_{t}\|u(t)\|\le R\,\Lambda(RT_0)$ ($\Lambda$ is nondecreasing).

*ML2 is false as stated [numerical] (`ml2_search.py`, `ml2_test.py`).*
- An adversarial search over data with $\mathcal S_1(u(0))\le K$ (alphabet $\{0,.5,.8,1,1.1,1.2,1.3,1.4,\sqrt{1+K}\}$ on 20 sites, bang-bang $f$) gives
  $\min_{t\in[5,20]}\mathcal S_1(t)=1.97>K=1.5$, and $2.11>K=2$.
- Decisively, take $n$ copies of the found 20-site block, each followed by two zeros, so that $\mathcal S_1(0)=1.5$ for every $n$, and use $f\equiv1$.
  Then $\sup_t\mathcal S_1\le3.33$ and $\sup u=1.603$ stay bounded. But the last time with $\mathcal S_1>1.5$ is $27.5,\,47.5,\,85.5,\,169,\,336$ for
  $n=1,2,4,8,16$, i.e. it grows linearly in $n$.
- A global supremum over a long chain never "returns" in bounded time, because different parts are at different stages. Any finite-horizon
  induction must use a localized functional. The same experiments support a two-level statement: $\mathcal S_1(0)\le1.5\Rightarrow\sup_t\mathcal S_1\le3.33$, $\sup u\le1.61$.

**Why ML1 is the right strengthening.** It is non-local, so it rules out long plateaus above level 1 (a plateau at $L>1$ has length at most
$K/(L^2-1)$). That is exactly what defeats local window regions (§2.3, H1). Physically, excess energy reaching a front is converted into front
displacement: sites filled from $0$ to $1$ carry no excess.

**Evidence for.** N3 (robust value $1.4823$, approached but never exceeded). The TW value is $1.3036$. Front collisions and alternating blocks only add
transient excess. Corollary 1.2 shows $\mathcal S_1$ is finite for all times.

**Against / difficulty.** $\{\mathcal S_\beta\le K\}$ is not invariant (§2.1): a peak at the left end of the maximizing window pulls energy at rate
$2u_{i-1}^2u_i$ while a front tip at the right end may emit nothing. A proof needs an end-corrected functional
$\Psi_{i,j}=\phi(u_{i-1},u_i)+\sum_{k=i}^j(u_k^2-\beta^2)+\psi(u_j,u_{j+1})$. Its derivative splits into a left part depending on
$(u_{i-2},\dots,u_{i+1})$ and a right part depending on $(u_{j-1},\dots,u_{j+2})$. Maximality of the window gives local constraints at each end
(e.g. $\Psi_{i,j\pm1}\le\Psi_{i,j}$). So invariance of $\{\sup\Psi\le K\}$ reduces to a finite-dimensional inequality
$\sup\mathcal L+\sup\mathcal R\le0$ in 4 variables per end, plus finitely many short-window cases. That problem is suited to interval/SOS
verification. I did not find admissible $\phi,\psi$; the obstruction is the left-end peak just described.

## 5. Code (`code_A/`)
`chain.py` (RK4 simulator), `explore1.py`, `search1.py` (greedy), `search_cma.py`, `adjoint_opt.py`, `inspect1.py`, `tw_b.py`, `tw_profile.py`,
`reach_sample.py`/`reach_analyze.py`, `excess.py` (excess functional + greedy search), `ml2_test.py`/`ml2_search.py` (tests of ML2),
`hj_triple.py`/`hj2.py`/`hj_forced.py` (semi-Lagrangian
closures), `hj_up.py`/`hj_up_dbg.py` (upwind closure), `check_forced.py` (tangency checker), `plateau_test.py` (non-invariance of the computed
region), `growth_const.py` (constants of T1).

## 6. Ledger entries proposed for NOTE
- A-T1 [proved, awaiting audit]: global well-posedness and positivity; $\sup_ju_j(t)\le\Lambda(t)\le6.62(1+t)$, $\le1/(1-t)$ for $t<1$ (§1).
- A-R1/R2 [proved, trivial]: ML1 ⇒ $C=\sqrt{1+K}$; ML2 ⇒ $C=\sqrt{1+K}\,\Lambda(\sqrt{1+K}T_0)$ (§4). ML2 itself [numerical: false for $K=1.5$
  and any fixed $T_0$; the return time grows linearly with the length of the rough data].
- A-F1 [proved]: box sets and excess sublevel sets are not invariant (§2.1).
- A-F2 [numerical/failed]: triple-window class (computed closure not invariant, explicit configuration reaching 2.5212 > 2.1171; upwind
  closure runs away) (§2.3).
- A-N [numerical]: TW 1.40068; front-into-$b$ table; adversarial 1.44477; $\max\mathcal S_1=1.4823$ (§3).
- Missing lemma: ML1, to be attacked via end-corrected excess functionals (§4).

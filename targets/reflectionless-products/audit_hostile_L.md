# Hostile audit L — `constructor_L.md` (twelfth pass), reflectionless-products (N060)

Curated by Paata Ivanisvili

Auditor: hostile referee (single pass), 2026-12-11, 07:56–08:15 UTC. Audited version: `constructor_L.md` version 4,
md5 `e5ae943f8474870a8acc080cf204470b` (checked). Not opened: `blind_statements_L.md` or any blind reconstruction of L.
Scratch code: `code_hostile_L/` (own implementation: Hurwitz zeta by Euler–Maclaurin, checked against mpmath to
$2\cdot10^{-14}$; own damped-Newton solver on the convex energy; configurations stored by their gaps so that $y$ and $1-y$ are
computed without cancellation; mpmath rechecks at 40–80 digits; it does not import `code_J/qmin.py` or `code_L/`).
Paper: `paper/reflectionless-products/main.tex` (version 9; numbering checked in `main.pdf`: Lemma 16.5 = PLG, 16.6 = continuous
mapping, 16.7 = discrete approximation, 16.8 = PLG passes to the limit, 16.10 = discrete maximum principle (K.7),
Theorem 16.12 = conditional reduction; the paper's Verification subsection records 16.5–16.8, 16.10, 16.12 as confirmed by
both checks).

STATUS: DONE.

## 0. Verdict

**Overall: VALID WITH FIXES (all fixes minor, listed in §5). No fatal and no serious gap found.** Every claim tagged
[proved] was read line by line; every inequality, index range, limit and cited hypothesis was checked, and the
load-bearing lemmas (L.2, L.H, L.9, L.1d, L.3, L.10/L.10′) were tested independently, with high-precision rechecks of every
suspicious double-precision value.

| claim | verdict |
|---|---|
| Lemma 1.1 (a), (b) | VALID |
| L.1 comparison principle | VALID |
| L.1a pinned barriers | VALID |
| L.1b uniqueness | VALID (credit the extremal-gap mechanism of [GK]) |
| L.1c reflection | VALID |
| L.1d merge stability | VALID |
| L.2 one-sided Riemann inequality | VALID (sharp; numerically confirmed) |
| L.3 merging lemma | VALID |
| L.4 single atom | VALID |
| L.H1 log-convexity | VALID |
| L.H2 two rows | VALID |
| Theorem L.H (HM) | VALID |
| Theorem L.9 (stretch) | VALID WITH FIXES (wording of step (d)) |
| Theorem L.10 | VALID |
| Corollary L.10′ ((DG$_{2\kappa_\beta^2}$) for all weights) | VALID |
| Corollary L.11 ((NS) is false) | VALID WITH FIXES (status labels only) |
| §10 numerics | spot-checked: agree with stored outputs and with independent reproduction |

**Consequence.** Given L.10′ and the verified Theorem 16.12(a) of the paper, statement (NS) of the paper (§17: "Let $\nu$ be
$k$-reflectionless and satisfy (H1) … Then $\nu(A'')=0$") is **refuted**: for $\nu_\star=m_1+\sum_j2^{-j}\sum_i\delta_{r_j+i}$ the limit
minimizer gives a 1-periodic $k$-reflectionless $\nu$ with PLG$(4/\kappa_\beta^2)$, hence (H1), and $\nu(A''\cap[0,1))=1$. By the
protocol this becomes "proved" only after the blind reconstruction of L also passes.

## 1. Line-by-line checks

### Lemma 1.1
(a) Corollary periodic ($P=1$) gives equality of the fields; antisymmetry forces the common value $0$. Correct.
(b) Lemma rearr gives a minimizer; Prop. minrefl makes the push-forward $k$-reflectionless. If two points of the family
$T(r/n+j)$ coincided at $y$, $\nu_\star|_{T^{-1}(\{y\})}$ would contain two point masses, against Lemma nomerge (verified; it uses
Theorem IP$^*$, verified). $q_{n-1}=T(\frac{n-1}n)\le T(1)=q_0+1$, strictly since $T(1)$ is another member of the family. Correct.

### L.1 (comparison principle)
* Index range: the extended sequences are nondecreasing (for $\rho\in\bar\Omega_n$, $\rho_{n-1}\le\rho_n=\rho_0+1$), so for
  $s<\sigma<s+n$: $\rho_{s+1}\le\rho_\sigma\le\rho_{s+n-1}=\rho_{s-1}+1$; with $\rho_s$ simple, $\rho_\sigma\in(\rho_s,\rho_s+1)$. So no other
  particle of $\rho$ is congruent to $\rho_s$ and $E_\rho(\rho_s)$ is a finite sum of values of $\Phi_1$ off $\mathbb Z$.
* Lifts: $u_\sigma=\rho_s-\rho_\sigma$, $v_\sigma=q_s-q_\sigma\in(-1,0)$, $u_\sigma-v_\sigma=D_s-D_\sigma\ge0$, $\Phi_1$ strictly decreasing on $(-1,0)$
  (Lemma periodic (iii)). $D$ is $n$-periodic, so $\sigma=s+1,\dots,s+n-1$ runs over all other residues; equality forces $D$
  constant. Minimum case symmetric. Only $\rho_s$ must be simple (blocks elsewhere are allowed; used in L.1d). **VALID.**

### L.1a (pinned barriers)
$\rho\in\Omega_n$ (all simple), $D_s=0$; if $\max D>0$ it is attained at $r\not\equiv s$ with $D$ nonconstant, so L.1 gives
$E_\rho(\rho_r)<0$. Non-strict hypothesis $E_\rho\ge0$ suffices (strictness comes from L.1). **VALID.**

### L.1b (uniqueness)
At a maximum point of $D=q'-q$ (all particles of $q'$ simple) L.1 gives $0\le0$, equality only for constant $D$. $n=1$
trivial. **VALID.** It replaces the single-pass Theorem discreteunique/Lemma unique for discrete configurations. Mechanism:
the extremal-gap comparison of Georgakopoulos–Kolountzakis [GK] (cited in the paper at Lemma 16.10), here for weighted,
cooperative fields ($\partial E_q(q_\sigma)/\partial q_\tau=c_\tau\psi>0$, a Kamke–Müller-type comparison) — credit it.

### L.1c (reflection)
$q'_{r+n}=q'_r+1$, gaps $\gamma_{-r-1}>0$, $E_{q'}(q'_r)=-E_q(q_{-r})$ by oddness and periodicity. **VALID.**

### L.1d (merge stability)
$\rho$ (weights $c^{**}$, block collapsed to $y_p$) is in $\bar\Omega_n$ since $q^*_{a-1}<q^*_a=y_p<q^*_{a+1}$; $E_\rho=E_{q^*}$ as functions,
so $E_\rho=0$ at the simple external particles. $D$ on $B$ decreases strictly from $\Gamma>0$ to $0$, so $D$ is nonconstant and
neither its maximum nor its minimum is attained at an external index (L.1, strict). Hence $0<D_\sigma<\Gamma$ externally;
the two gap identities are correct; also for $n-p=1$ ($D_{b-1}=D_{b+p}$). **VALID.**

### L.2 (one-sided Riemann inequality)
* Fubini: for $v<g$, $F(g)-F(v)=-\int_v^g\psi(t+u)du$; for $v>g$, $\int_g^v\psi(t+u)du$; exchanging gives $w(u)=-u$ on $(0,g)$,
  $W-u$ on $(g,W)$. Integrability at $u\to0$ ($t=0$: $u\psi(u)\sim\beta u^{-\beta}$) and at $t+u\to1$ ($(1-z)\psi(z)\sim\beta(1-z)^{-\beta}$). Correct.
* $\psi_R$ part: $\psi_R$ increasing; $w\,(\psi_R(t+\cdot)-\psi_R(t+g))\ge0$ pointwise; $\int_0^Ww=\frac{W(W-2g)}2\ge0$ as $g=\kappa W<W/2$
  ($\kappa_\beta<e^{-1}$). Correct.
* $\psi_L$ part: $w_\pm$ are integrable against $\psi_L(t+\cdot)$ (near $0$: $u\psi_L(u)=O(u^{-\beta})$; on $(g,W)$: $\psi_L\le\psi_L(g)$), so
  termwise summation by monotone convergence is legitimate. Recomputed:
  $I(0)=-\frac{g^{1-\beta}}{1-\beta}+\frac{W(g^{-\beta}-W^{-\beta})}\beta-\frac{W^{1-\beta}-g^{1-\beta}}{1-\beta}=W^{1-\beta}\bigl[\frac{\kappa^{-\beta}-1}\beta-\frac1{1-\beta}\bigr]$; the bracket
  is $\ge0$ iff $\kappa^{-\beta}\ge\frac1{1-\beta}$ iff $\kappa\le\kappa_\beta$. For $a>0$: $h=(u/(a+u))^{1+\beta}$ increasing, $wu^{-1-\beta}$ changes sign
  once at $g$ ($-\to+$), so $I(a)\ge h(g)I(0)\ge0$. At $\kappa=\kappa_\beta$, $I(0)=0$ and the non-strict conclusion is all L.3 needs.
* **VALID.** Numerics (§2(a)): sharp, and fails for $1.02\kappa_\beta$.

### L.3 (merging lemma)
* $p\ell\le(y_p-y_1)+(x_{b+p}-y_p)\le x_{b+n-1}-y_1<1$ ($x_{b+n-1}<q^{**}_{b+n}=y_1+1$). Correct.
* Barrier in $\Omega_{n-p+1}$: $x_{b+p}-\zeta\ge\kappa_\beta p\ell>0$; $\zeta-x_{b-1}>(y_p-y_1)+\ell-\kappa_\beta p\ell\ge p\ell(1-\kappa_\beta)>0$, which is the
  cyclic condition $x_{b+n-1}<\zeta+1$. Correct.
* Fields: only $E_{q^{**}}(x_\sigma)=0$ at external $\sigma$ is used (Remark (1) correct). With $x\in[x_{b+p},x_{b+n-1}]\subset(y_p,y_1+1)$:
  $x-\zeta\in(0,1)$, $x-y_i\in(0,1)$. No sign of $\Phi_1(x-\zeta)$ is needed. Correct.
* Riemann sum: $z_i\ge u+(i-1)\ell$, $z_p<1$; each value at a right endpoint is at most the mean over the cell of length $\ell$
  to its left; all cells in $[u-\ell,u+(p-1)\ell]\subset[0,z_p]\subset[0,1)$, where $\Phi_1$ decreases (if $u=\ell$ the first cell starts
  at the integrable singularity $0$; fine). Correct.
* L.2 with $W\to p\ell\le1$, $t=u-\ell\ge0$, $t+p\ell\le z_p<1$; $t+\kappa_\beta p\ell=x-\zeta$. Hypotheses hold. $E_\rho(x_\sigma)\ge(W-pm)\Phi_1(x-\zeta)=0$
  (equal weights in the block are essential here, and assumed).
* Pinned comparison L.1a at the atom ($n-p+1\ge2$, $\rho\in\Omega_{n-p+1}$, $q^*$ an equilibrium for $c^*$): $q^*_{a+1}\ge x_{b+p}$. Correct.
* (ii) by L.1c: reflection maps the block to a block of equal weights with the same internal gaps, the gap before to the gap
  after, and commutes with merging. Remark (2) follows from L.1d. **VALID.**

### L.4 (single atom)
$E_U(r/N)=0$ ($l\leftrightarrow N-l$, $\Phi_1(\frac12)=0$); L.3 with $\ell=m$, $2\le p<N$; ratio $\frac{2p}{p+1}\kappa_\beta$. **VALID.**

### L.H (monotone harmonic measure)
* $\eta$: $J=\partial(E_q(q_\sigma))/\partial q=-\mathrm{diag}(c)^{-1}L$; the quadratic form of $L_{\rm ext}$ is $\frac12\sum c_\sigma c_\tau\psi(q_\sigma-q_\tau)(x_\sigma-x_\tau)^2$
  with $x_r=x_{r+1}=0$, positive for $x\ne0$. Continuity on $\Omega_n\times(0,\infty)^n$ clear. The even 1-periodic extension of $\psi$ is
  consistent ($\psi(1-z)=\psi(z)$) and equals $-\Phi_1'$ off $\mathbb Z$. Correct.
* L.H1: $ff''-f'^2=(1+\beta)f^2/(z+j)^2$ verified; Cauchy–Schwarz plus $f_j'^2/f_j<f_j''$ termwise; series of $f_j,f_j',f_j''$ converge
  locally uniformly ($f_j''=O(j^{-3-\beta})$). **VALID.**
* L.H2: all terms of $\sum a_\tau(\rho_\tau-\theta)h_\tau=0$ are $\ge0$; at most one $\tau^*$ with $\rho_{\tau^*}=\theta$, then $a_{\tau^*}h_{\tau^*}=0$. Edge cases
  $\tau_0\in\{0,M\}$ fine. **VALID.**
* $G$ open (finitely many strict inequalities of continuous functions); $\mathcal C$ convex.
* $G\ne\emptyset$: the unmultiplied system (6.1) has matrix $D+\varepsilon L'$, $D$ positive diagonal, invertible at $\varepsilon=0$, so
  $\eta^\varepsilon\to\eta^0$; $\eta^0_\sigma=(1+1/R_g(u_\sigma))^{-1}$ strictly decreasing, values in $(0,1)$. Correct.
* $G$ closed in $\mathcal C$: the limit $\eta$ is nonincreasing along $r+1,\dots,r+n$, so values lie in $[0,1]$. $\sigma=r+1$: $\eta_{r+2}$ is a
  positive average including $\eta_r=0$ (for $n=3$, $r+2$ is still external) — contradiction; $\sigma=r+n-1$ symmetric. Otherwise
  ($n\ge4$) $i,i+1$ both external, (6.1) at both, mutual term vanishes; signs: $\{i+2,\dots,r+n\}$ come after $i+1$ in the chain
  ($h\ge0$), $\{r+n+1,\dots,i+n-1\}\equiv\{r+1,\dots,i-1\}$ before $i$ ($h\le0$), both blocks nonempty; lifts in $(q_{i+1},q_i+1)$
  increasing along the list, $\psi(q_{i+1}-q_\tau)=\psi(u_\tau)$, $\psi(q_i-q_\tau)=\psi(u_\tau+\delta)$, $u_\tau+\delta\in(0,1)$. With
  $a_\tau=\psi(u_\tau+\delta)$, $\rho_\tau=R_\delta(u_\tau)$ the two equations are exactly those of L.H2, so $h=0$ and $\eta_r=\eta_{r+1}$: contradiction.
  Bookkeeping checked for $i=r+2$ and $i=r+n-2$. (The step really shows: weakly monotone $\Rightarrow$ strictly monotone.)
* **Theorem L.H: VALID.** Mechanism: $\{\psi(\cdot),\psi(\cdot+\delta)\}$ is a Chebyshev system of order 2 because $\psi$ is log-convex,
  and a vector orthogonal to it must change sign at least twice; the clopen argument propagates monotonicity.

### L.9 (merging never shrinks the other gaps)
* Convexity: on $\bar\Omega_n$, $q_\sigma-q_\tau\in[0,1]$ for $\sigma>\tau$, and $\mathcal V$ is strictly convex on $[0,1]$ (Lemma potential: $\mathcal V''=\psi>0$
  on $(0,1)$, continuous on $[0,1]$). ($\mathcal V$ is not convex on $\mathbb R$ — upward cusps at $\mathbb Z$ — but only $[0,1]$ is used.) $E_n$
  is convex, strictly along segments on which some difference varies; $\partial E_n/\partial q_\sigma=-c_\sigma E_q(q_\sigma)$ ($\mathcal V'$ odd). Correct.
* (a) Unique minimizer on the compact convex $A_t$. Correct.
* (b) For $0<t<1$: a maximal coincidence block cannot contain both $0$ and $1$; if it contains $1$, $1$ is its first point and
  the moved last point is $\ne0,1$; otherwise the first point is moved left, and if the block contains $0$ (as $n\equiv0$ with
  $q_k=\dots=q_{n-1}=1$), $0$ is its last point and $k\ge2$. Maximality keeps the new point in $A_t$. For pairs whose difference
  is near $1$ (block containing $0$) one uses $\mathcal V(1-\delta)=\mathcal V(\delta)$ (evenness + periodicity, Lemma potential). Energy change
  $-w\delta^{1-\beta}/(1-\beta)+O(\delta)$, $w>0$. As in Lemma nomerge / Theorem discreteunique. Correct.
* (c) $A_t\cap\Omega_n$ is relatively open, convex, dense in $A_t$; a critical point of the convex $C^1$ function in the free
  directions minimizes on $A_t$; unique by (a). $q(\gamma^{**})=q^{**}$. Correct.
* (d) $E_n(q)=E^*(\hat q)$ on $A_0$ (diagonal terms included in both; otherwise up to a constant). **Fix:** "as in (b)" needs a
  one-line adaptation — in the merged problem the pinned particle $a$ can be an interior point of a coincidence block (e.g.
  $\hat q_{n-1}=1$, $\hat q_2=0$); move whichever end point of the block is not $a$. Then the minimizer is in $\Omega_{n-1}$ ($n-1\ge2$),
  its free fields vanish, the field at $a$ vanishes by $\sum c^*_\sigma E(\hat q_\sigma)=0$, and L.1b identifies it with $q^*$. Correct after fix.
* (e) The piecewise-linear order-preserving transports $q'\mapsto q'_k\in A_{t_k}$ converge to $q'$; continuity of $E_n$ on $\bar\Omega_n$ and (a)
  identify every limit point. Correct.
* (f) $\partial E_q(q_\sigma)/\partial q_\tau=c_\tau\psi(q_\sigma-q_\tau)$, $\partial E_q(q_\sigma)/\partial q_\sigma=-\sum_{\tau\ne\sigma}c_\tau\psi$, so $\partial_xG=-\mathrm{diag}(c_\sigma)^{-1}L_{\rm ext}$;
  $\partial_sG_\sigma=c_{r+1}\psi(q_\sigma-q_{r+1})$; differentiation gives (6.1) with $\eta_r=0$, $\eta_{r+1}=1$. The analytic IFT branch lies in
  $\Omega_n$ and is $q(s)$ by (c). Correct.
* (g) L.H gives $\frac d{dt}(q_{\sigma+1}-q_\sigma)<0$ for consecutive external $\sigma,\sigma+1$ on $(0,\gamma^{**}]$; continuity at $0$ by (e). Block merging one
  neighbour at a time keeps external pairs external; with $<3$ particles nothing to prove. Correct.
* **VALID WITH FIXES** (wording of (d) only).

### L.10, L.10′
* (i) Units consecutive in $c$ stay consecutive in every $c^{(k)}$ and are never in a merged block; L.9 holds for arbitrary
  weights, so the intermediate pair merges are covered; $U_r=r/N$ by L.4 and L.1b. Correct.
* (ii) In $c'$ the block's internal gaps and its gap to $u$ are unit–unit gaps, $\ge m$ by (i); L.3(i), $\ell=m$, $p<n+p-1$ iff $n\ge2$.
  Unit before $j$: L.3(ii). Correct.
* (iii) (i) for the internal gaps, (ii) applied to $c''$ for the gap from $j$ to the first unit; L.3(ii) with $\ell=\min(m,\kappa_\beta W)$.
  The logical order is (i) for all weight vectors $\to$ (ii) for all $\to$ (iii); no circularity; $n=2$ (two atoms) and vectors
  without original units are covered. $\min(1,\kappa_\beta W/m)\ge2\kappa_\beta$ since $W\ge2m$, $2\kappa_\beta<1$. Ratios correct. **VALID.**
* L.10′: rational $c^k\to c$ with common denominators $N_k\ge n$; uniform gap $\delta>0$; compactness; continuity of $\Phi_1$ off $\mathbb Z$;
  L.1b. **VALID.**

### L.11
* Theorem 16.12(a) assumes exactly "every $\nu_n$ satisfies (DG$_\kappa$)", i.e. $\gamma_s\ge\kappa\mu_s/M_n$, $\mu_s=\frac12(c_s+c_{s+1})$; L.10′ gives it with
  $\kappa=2\kappa_\beta^2$. Its proof shows each $\nu_n$ is $k$-reflectionless and discrete with finitely many atoms per period, distinct
  mod 1, in the cyclic order of the weights, so Lemma 1.1(a) makes it an equilibrium in $\Omega_n$. Conclusions: PLG$(4M_\star/\kappa)=$
  PLG$(2M_\star/\kappa_\beta^2)$, (H1) (Lemma 16.5), $\nu(A''\cap[0,1))=\mu([0,1))>0$, $\nu_{\rm na}\le(2M_\star/\kappa_\beta^2)m_1$. Applies verbatim.
* (NS) of the paper (§17) is exactly "(H1) + $k$-reflectionless $\Rightarrow\nu(A'')=0$"; refuted. Example constants ($M_\star=2$:
  PLG$(4/\kappa_\beta^2)$, density $\le4/\kappa_\beta^2$, $|S\cap[0,1)|\ge\kappa_\beta^2/4$) agree with Theorem 16.12(a).
* **VALID WITH FIXES** (status labels; §5).

## 2. Independent numerics (evidence only; `code_hostile_L/`)

(a) **L.2** (`t_L2.py` → `t_L2.txt`, mpmath 30 digits, antiderivative $(\zeta(\beta-1,y)+\zeta(\beta-1,1-y))/(1-\beta)$; grid $W\in\{10^{-8},\dots,10^{-1}\}\cup\{0.05,\dots,1\}$,
$t/(1-W)\in\{0,10^{-6},0.01,\dots,0.99,1\}$, $\beta\in\{0.02,0.1,0.3,0.5,0.7,0.9,0.97,0.995\}$): relative margin positive everywhere, minimal
at $t=0$, $W=10^{-8}$ (sharp case). With $\kappa=1.02\kappa_\beta$, $t=0$, $W=10^{-8}$ the margin is negative ($-2\cdot10^{-4}$ to $-10^{-2}$):
the constant $\kappa_\beta$ is sharp and the test detects violations.

(b) **(HM)** (`t_HM.py`, `t_HM2.py` → `t_HM*.txt`): 3000 configurations (uniform; clusters of widths $10^{-5}$–$10^{-1}$; geometric
two-sided accumulation), $n<50$, weights $e^{\pm10}$, $\beta\in\{0.01,\dots,0.99\}$. Double precision is unreliable in extreme cases
(apparent increases up to $+1.43$). The 25 first flagged cases and the 12 worst apparent violations ($+1.43$, $+0.25$, $+0.19$,
…) were recomputed with 50 and 80 digits: all negative (max $-1.8\cdot10^{-33}$), the two precisions agreeing. Large extreme
cases ($n=155,143,155$, $\beta=0.5,0.9,0.99$, cluster widths down to $10^{-5}$, weights $e^{\pm12}$, 50 digits): all negative. No
counterexample.

(c) **L.9, L.1d, L.3, L.10′** (`t_L9.py`, `t_L9mp.py`, `t_L10.py`): 150 random equilibria ($n\le21$, weights $e^{\pm4}$, heavy atoms
$10^1$–$10^3$ among units, mixed $10^{-3}/1/10^3$; $\beta\in\{0.1,0.5,0.9,0.97\}$), merging a random adjacent pair. Double precision gave a
smallest relative change of an external gap of $-2.0\cdot10^{-9}$; the 6 most negative cases recomputed by Newton in 40 digits
(residuals $\le3\cdot10^{-35}$) are all **positive** ($+7\cdot10^{-20}$ to $+5\cdot10^{-13}$): L.9 survives. L.1d: $\min(D,\Gamma-D)/\Gamma\ge8.8\cdot10^{-7}>0$.
L.3: gap after the merged block $\ge1.59\,\kappa_\beta p\ell$. L.10′: $\min_r\gamma_r/(\kappa_\beta^2(c_r+c_{r+1}))\ge4.0$. L.10 on 24 integer weight
vectors: unit–unit gaps $\ge1.0012\,m$, atom–unit $\ge1.417\,\kappa_\beta W$, atom–atom $\ge2.06\cdot2\kappa_\beta^2\max(W,W')$.

## 3. Spot-check of §10 against `code_L/`

All quoted figures agree with the stored outputs: `check_L2.txt` (margins positive, minimal at $W=10^{-6}$, $t=0$; single atom
gap$/W$: $0.7407/0.4614$, $0.7340/0.4309$, $0.7192/0.3657$ for $\beta=0.3,0.5,0.9$, $p=2/100$ — my own solver reproduces the $p=2$
values to 5 digits: $0.74073$, $0.73403$, $0.71924$); `stretch_test.txt` (36 runs, min change $+6.70\cdot10^{-7}m$, medium ratios
$1.0004$–$1.039$, residuals $\le2.2\cdot10^{-11}$); `med_adversarial.txt` (57 runs, unit–unit $1.015$–$12.25\,m$, atom gap$/(\kappa_\beta W)$
$1.514$–$9.478$, stretch $\ge+2.0\cdot10^{-11}m$); `adjacent_atoms.txt` (30 runs, minima $4.968$, $6.963$, $64.43$; atom–atom $\ge2.52$); HM files
as quoted ($+1.3\cdot10^{-11}$, $-8\cdot10^{-26}$ at 50 digits; 18/4000 apparent, 12 rechecked negative; $+0.276$ at $n=173$ not
rechecked — my §2(b) covers that regime); `logconvex_check.txt` positive. Note: the stretch minimum $+2.0\cdot10^{-11}m$ in
`med_adversarial.txt` is at the double-precision noise level; it is evidence of non-negativity only together with §2(c).

## 4. Novelty (searches: three web searches on weighted 1D periodic Riesz equilibria / merging / gap laws, and on
log-convex conductances, discrete harmonic measure, Chebyshev systems; plus the references already in the paper)

* **L.1/L.1b (comparison principle, uniqueness):** KNOWN mechanism — the extremal-gap/extremal-displacement argument of
  Georgakopoulos–Kolountzakis (Proc. AMS 145 (2017)) for equal particles, and the classical comparison principle for
  cooperative systems; uniqueness also follows from convexity (Ventevogel; Sandier–Serfaty, Prop. 4.3; Theorem
  discreteunique). The weighted barrier form L.1a and L.1d are routine extensions. Credit [GK].
* **L.2:** elementary, with the sharp constant $(1-\beta)^{1/\beta}$; not found; NEW AS FAR AS I CAN TELL (minor).
* **L.H (monotone harmonic measure on the complete graph with conductances $c_\sigma c_\tau\psi(q_\sigma-q_\tau)$, $\psi$ log-convex):**
  NEW AS FAR AS I CAN TELL. The tools are classical: Chebyshev systems / sign-change counting (Karlin–Studden 1966; Karlin,
  *Total Positivity* 1968). Related but different: Benko–Dragnev–Totik, *Convexity of harmonic densities*, Rev. Mat.
  Iberoam. 28 (2012) (log-convexity of harmonic and equilibrium densities on circles and lines, continuous setting).
* **L.9 (merging never shrinks the other gaps) and L.10/L.10′ (a linear gap law for every weight vector):** NEW AS FAR AS I
  CAN TELL. Related in spirit: monotonicity of electrostatic equilibria in a parameter (A. Markov's theorem on zeros of
  orthogonal polynomials, Stieltjes' electrostatics and their extensions), which concerns logarithmic interactions with
  external fields, not periodic Riesz kernels with merging. Found only equal-weight rigidity ([GK]; circular Riesz gas
  rigidity, e.g. arXiv:2112.05881) and weighted minimal-energy asymptotics in other regimes. A dedicated literature pass
  (OpenAlex citing works of [GK] and of Benko–Dragnev–Totik) is recommended before publication.

## 5. Required fixes (all minor, fully specified)

1. **L.11 tag and §0/§1/§11 wording:** replace "single-pass (K), under audit" and "conditionally only on K.4–K.6" by "using the
   verified Lemmas 16.5–16.8 and Theorem 16.12 of the paper (hostile K + blind K)". The only remaining protocol condition for
   "(NS) is false" is the blind reconstruction of L itself.
2. **L.9(d):** replace "As in (b)" by: "If the minimizer of $E^*$ under $\hat q_a=0$ had a maximal coincidence block, move an end
   point of the block different from $a$ (one exists, as the block has at least two points) by $\delta$ away from the block; the
   energy changes by $-w\delta^{1-\beta}/(1-\beta)+O(\delta)$, $w>0$."
3. **L.9(b):** add "(for pairs with difference near $1$ use $\mathcal V(1-\delta)=\mathcal V(\delta)$, Lemma potential)".
4. **L.1b:** credit the extremal-displacement mechanism to [GK] (and note that uniqueness for discrete configurations was
   previously available only through the single-pass Theorem discreteunique).
5. **§10:** state that double-precision (HM) values are unreliable for widths $\lesssim10^{-3}$ and weight ranges $\gtrsim e^{\pm10}$
   (apparent violations up to $+1.43$ here), and that every rechecked case is negative in high precision; record that the
   $n=173$ case was not rechecked.

## 6. Conclusion

No error found in the chain L.1 → L.2 → L.3 → L.H → L.9 → L.10 → L.10′. With the verified Theorem 16.12(a), the measure
of Theorem ND for $\nu_\star=m_1+\sum_j2^{-j}\sum_i\delta_{r_j+i}$ is $k$-reflectionless, satisfies PLG$(4/\kappa_\beta^2)$ and (H1), and gives mass
$1$ per period to $A''$. **(NS) under (H1) is refuted** (subject only to the protocol's blind reconstruction of L).

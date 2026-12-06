# Blind reconstruction: the constant $c$ in $\mathbb B = c\,\Phi$ on $[\sqrt3,\infty)$ (level 1)

Role: blind reconstructor. Source: Nazarov–Vasyunin–Volberg, *On a Bellman function associated with the
Chang–Wilson–Wolff theorem: a case study* (arXiv:2204.01336, TeX in `data/src/P135/`).
Phase 1 was written before any other file in `targets/cww-constant/` was opened (only `targets/ROLES.md`
and the paper were read). Code: `targets/cww-constant/blind_code/` (small files; large arrays only in `/tmp`).
Tags: [proved], [proved, computer-assisted] (ball arithmetic, reproducible), [conditional on X], [numerical], [failed].

## 0. Phase 1 results (summary)

| item | statement | tag |
|---|---|---|
| L | $c \ge 1.286112477438929$ | [proved, computer-assisted]; uses only non-computer-assisted results of the paper |
| U | $c \le 1.3007107$ | [proved, computer-assisted]; **unconditional** (does not use the computer-assisted identity on $[0,1]$) |
| V | $c \approx 1.2861124774389$ (conjecture: $c$ equals the anchor-chain value of §2) | [numerical] |
| R | the values of $\mathbb B$ on $(0,1)$ appear irrelevant for $c$ | [numerical] |
| (3) | $\mathbb B$ is not of the form $\alpha\Phi+\beta$ on any subinterval of $(0,\sqrt3)$ | [proved], non-computer-assisted |

Consequences for the claims (Phase 1 view, before reading the constructor's file): claim (1) is implied by L
(margin $\approx 1.96\cdot10^{-10}$); claim (2) is consistent with V (it lies $2.27\cdot10^{-6}$ above the
conjectured value), but I could not certify an upper bound that sharp; claim (3) is proved independently in §5.

## 1. Setting and the facts used

Notation as in the paper: $\mathbb B(x)=\sup\{|\{f\ge x\}| : \|Sf\|_\infty\le1\}$ (dyadic square function);
$X(x,\tau)=\frac{x+\tau}{\sqrt{1-\tau^2}}$; $M[a,b]=\frac{a+b}{\sqrt{4+(a-b)^2}}$;
$\Phi(x)=\int_x^\infty e^{-y^2/2}dy$; $\widetilde{\mathbb B}(x)=1$ for $x\le0$ and $\frac1{1+x^2}$ for $x\ge0$.
"Bellman inequality" for a function $S$ at $(x,\tau)$: $S(x)\ge\frac12[S(X(x,-\tau))+S(X(x,\tau))]$.
Equivalently (triple form) $S(M[u,v])\ge\frac12(S(u)+S(v))$ for all real $u,v$.

Facts from the paper used below; all of them are non-computer-assisted:

- **(F1)** Least supersolution: if $S\ge0$, $S=1$ on $(-\infty,0]$ and $S$ satisfies the Bellman inequality for all
  $x\in\mathbb R$, $\tau\in(-1,1)$, then $\mathbb B\le S$.
- **(F2)** $\mathbb B$ satisfies the Bellman inequality, in triple form, for all real $u,v$.
- **(F3)** $\mathbb B(1)\ge\frac12$ (test function $h_I$).
- **(F4)** $\mathbb B=c\,\Phi$ on $[\sqrt3,\infty)$.
- **(F5)** $\mathbb B/\Phi$ is nondecreasing, so $\mathbb B\le c\Phi$ on $\mathbb R$ and $c=\sup\mathbb B/\Phi$.
- **(F6)** $\mathbb B$ is strictly decreasing on $[0,\infty)$.
- **(F7)** $\widetilde{\mathbb B}$ is a supersolution on all of $\mathbb R$.
  The paper checks this directly only when $x,X(x,\pm\tau)\ge0$. In general it follows because $\widetilde{\mathbb B}$
  is the sup-Bellman function of the $L^2$ problem ($\int f=0$, $\int f^2\le1$, Cantelli). The splitting
  $f=\mp\tau+\sqrt{1-\tau^2}\,f_\mp(2\cdot)$ on the two halves keeps mean $0$ and $\int f^2\le\tau^2+(1-\tau^2)$.
- **(F8)** $\Phi$ satisfies the Bellman inequality at every $x\ge\sqrt3$, for all $\tau$.
  Proof: let $h(\tau)=\Phi(X(x,-\tau))+\Phi(X(x,\tau))$. Then
  $h'(\tau)=E\,(1-\tau^2)^{-3/2}\,q(\tau)$, where $E>0$, $w=\frac{x\tau}{1-\tau^2}$ and
  $q=(1-x\tau)e^{w}-(1+x\tau)e^{-w}$.
  For $\tau\ge1/x$ clearly $q<0$. For $\tau<1/x$, $q\le0$ iff $\sum_{k\ge0}x\tau^{2k+1}\bigl(\tfrac{x^{2k}}{2k+1}-1\bigr)\ge0$,
  which holds termwise when $x^2\ge3$. Hence $h(\tau)\le h(0)=2\Phi(x)$.
- **(CA)** $\mathbb B=1-\mathbb A^{-1}$ on $[0,1]$: this one is computer-assisted. It is **not used** anywhere in L, U or (3).

## 2. Certified lower bound L [proved, computer-assisted]

**Lemma (anchor chain).** Let $y_2,\dots,y_m$ satisfy $y_k^2\ge3$. Put $a_1=1$ and $a_k=M[a_{k-1},y_k]$. Let
$D_m=\Phi(a_m)-\sum_{k=2}^m2^{k-m-1}\Phi(y_k)$. If $D_m>0$, then $c\ge 2^{-m}/D_m$.

*Proof.* By (F2) and (F4), $\mathbb B(a_k)\ge\frac12\mathbb B(a_{k-1})+\frac c2\Phi(y_k)$. Iterating and using (F3):
$\mathbb B(a_m)\ge2^{-m}+c\sum_{k=2}^m2^{k-m-1}\Phi(y_k)$. By (F5), $\mathbb B(a_m)\le c\Phi(a_m)$. Rearranging gives the bound. $\square$

**Certificate.** `blind_code/chain_cert.py` uses python-flint `arb` at 256 bits.
- It uses the rational values $y=(2.64385025,\,1.99926818,\,1.79695936,\,1.74586858,\,1.73472176,\,1.73267513,\,1.73220387,\,1.73208450,\,1.73205916)$.
- It checks $y_k^2\ge3$ exactly and $D_m>0$ rigorously.
- It prints a lower bound for each $m$, rounded down: $m=2$: 1.28542777778; $m=3$: 1.28610986558; $m=4$: 1.28611247449; $m=5$: 1.28611247743677; $m\ge7$: 1.2861124774389298.
- Final output: **CERTIFIED $c\ge1.286112477438929$**.
- Anchors: $a_2=1.40750651849947$, $a_3=1.63338930049245$, $a_4=1.70946672567991$, $a_5=1.72738155844905$, …, $\to\sqrt3$.
- The $y$'s are float optima of the chain functional (`chain.py`, Nelder–Mead). The functional saturates at
  $\approx1.28611247743893$ for $m\ge7$.

Reproduce with `cd targets/cww-constant/blind_code && python3 chain_cert.py` (under 1 s).

## 3. Certified unconditional upper bound U [proved, computer-assisted]

**Construction.** Let $P(x)=\sum_{k=0}^{14}a_kT_k(w(x))$, with $w=2\frac{\Phi(x)-U_S}{U_E-U_S}-1$, where $U_S\approx\Phi(1.8)$
and $U_E\approx\Phi(0.8)$ are fixed doubles. The coefficients $a_k$ and
$C=1.3007106421770716$ are in `blind_code/ub_design.json`; every double there is read as an exact dyadic rational.
Let $\hat P=P$ on $[0.85,\,2.0]$ and $\hat P=+\infty$ elsewhere. Define
$$S=\min\bigl(\widetilde{\mathbb B},\ \hat P,\ C\Phi\bigr).$$
$P$ crosses $\widetilde{\mathbb B}$ near $x_c=1.005$ and $C\Phi$ near $x^*=1.8$. Thus $S=\widetilde{\mathbb B}$ on $[0,\approx1.005]$,
$S=P$ in between, and $S=C\Phi$ on $[\approx1.8,\infty)$.

**Proposition.** $S$ is a supersolution. Hence, by (F1) and (F4), $c\,\Phi(2)=\mathbb B(2)\le S(2)\le C\Phi(2)$, i.e. **$c\le C<1.3007107$**.

*Proof.* The ball-arithmetic checks below are all performed by `blind_code/ub_verify.py` (python-flint `arb`, 96 bits).
The Chebyshev derivative coefficients are computed exactly with `Fraction`.

- S2: $P'<0$ on $[0.85,2]$.
- S3: $P>\widetilde{\mathbb B}$ on $[0.85,\,1.0049]$.
- S4: $P>C\Phi$ on $[1.801,\,2]$.
- S5: $\widetilde{\mathbb B}<C\Phi$ on $[0,0.85]$, $\min(\widetilde{\mathbb B},P)<C\Phi$ on $[0.85,\sqrt3]$, and $C\Phi(0)>1$.

From these, $S$ is continuous, nonincreasing, $S\ge0$, and $S=1$ on $(-\infty,0]$. Fix a middle point $x$. Then one of the following holds:

- (i) $S(x)=\widetilde{\mathbb B}(x)$. Then the Bellman inequality follows from (F7), since $S\le\widetilde{\mathbb B}$.
- (ii) $S(x)=C\Phi(x)$. By S5 this forces $x\ge\sqrt3$, and the inequality follows from (F8), since $S\le C\Phi$.
- (iii) $S(x)=P(x)$ and neither (i) nor (ii) applies. By S3 and S4, $x$ lies in the cover $(1.0049,\,1.801)$, and the
  inequality reads $F_P(x,\tau):=P(x)-\frac12S(X(x,-\tau))-\frac12S(X(x,\tau))\ge0$. Three regimes:
  - *Small $\tau\in(0,0.085]$.* The children stay in $(0.85,2)$, where $S\le P$. So
    $F_P\ge P(x)-\frac12[P(X_-)+P(X_+)]=-\frac12\int_0^\tau(\tau-t)Q(x,t)\,dt$, with $Q=\varphi''(t)+\varphi''(-t)$ and
    $\varphi(r)=P(X(x,r))$. Check QS: $Q<0$ on cover$\times[0,0.085]$ (151,854 boxes).
  - *$\tau\in[0.085,\,0.9971]$.* Check BB: centred-form bisection. On each box, $F_P\ge F_P(\text{centre})-|\partial_xF_P|h_x-|\partial_\tau F_P|h_\tau$.
    The derivative of $S$ on a child range is enclosed by the hull of the derivatives of all possibly active pieces,
    which is valid because $S$ is a min of analytic functions. 46,162 boxes; smallest width $9.7\cdot10^{-5}$.
  - *$\tau\in[0.9971,1)$.* Check TL. Since $0.9971\ge1/x$ on the cover, $X(x,\pm\tau)$ is increasing in $\tau$ and in $x$, and $S,P$ are nonincreasing.
    So $F_P\ge P(x_b)-\frac12S(X(x_a,-0.9971))-\frac12S(X(x_a,0.9971))>0$ on 4,000 cells.

$\tau<0$ follows by symmetry. $\square$

Reproduce with `cd targets/cww-constant/blind_code && python3 ub_verify.py`: about 40 s on one core; log in `ub_verify.log`.
The first passing design had $C=1.3115021$ (`ub_design_C13115.json`).

**How the design was found** (floats only; not part of the proof): `ub_design.py` and `ub_freeze.py` run a linear programme
in the coefficients and $C$ with constraint generation. The constraints are sampled Bellman inequalities with margin $10^{-5}$ for $\tau\ge0.08$,
$Q\le-0.002$ on the strip, $\sigma''\le-0.03$, and the ordering conditions S3–S5.

**Why U is not sharper.** Freezing $\widetilde{\mathbb B}$ on $[0,x_c]$ makes $S$ trivially valid near $x=1$.
There, $\widetilde{\mathbb B}$ is tight for every $\tau$, so a box search cannot reach $x=1$. The cost is that the
constant of the least supersolution with that boundary data grows like $c+0.5(x_c-1)$ ([numerical], level-11 lower iteration, `vi_tildeB_xc.py`):

| $x_c$ | 1.00 | 1.02 | 1.05 | 1.10 | 1.20 | 1.30 |
|---|---|---|---|---|---|---|
| constant $\ge$ | 1.286106 | 1.296408 | 1.313156 | 1.346235 | 1.427832 | 1.534119 |

So this explicit single-polynomial class cannot go below about 1.2886 at $x_c=1.005$. The remaining loss (to 1.3007)
comes from approximating a fractal extremal profile (§4) with one smooth polynomial. A sharper certificate would need
piecewise pieces with kinks at the anchors $a_k$, plus an analytic treatment of the corners $(x,\tau)\to(1,0)$ and $(1,1)$.

## 4. Numerical evidence on the true value [numerical]

*Value-variable lower iteration* (`explore4.py`, `vi_levels.py`). Write $G=\mathbb B^{-1}$, which satisfies
$G(\frac{s+t}2)\ge M[G(s),G(t)]$. Start from $G_L\le G$ (zero data plus the bridge on $[\frac12,1]$) and repeatedly apply
$G_L(\frac{s+t}2)\leftarrow\max(G_L,M[G_L(s),G_L(t)])$ on the dyadic grid $s=k/2^n$, together with the closure
$\mathbb B(y)\ge\Phi(y)\mathbb B(a)/\Phi(a)$ for $y\ge a$ (from F5). Every step is a valid inequality, so in exact arithmetic
$\max_s s/\Phi(G_L(s))\le c$. The bridge on $[\frac12,1]$ encodes (CA); with $\widetilde{\mathbb B}^{-1}$ there instead
(`vi_tildeB.py`) the values are identical to 12 digits (item R).

| $n$ | 8 | 9 | 10 | 11 | 12 | 13 | 14* |
|---|---|---|---|---|---|---|---|
| lower value | 1.2859536951 | 1.2860324376 | 1.2861060473 | 1.2861060473 | 1.2861124507273 | 1.2861124507312 | 1.2861124508401 |

\*Level 14 stopped at the sweep cap (1999 sweeps), so it is not fully converged.
The values increase in plateaus and stay below the chain value $1.2861124774389$.
The optimal splits found by the iteration reproduce the chain of §2:
$a_{k+1}=M[a_k,y_{k+1}]$ with $y_{k+1}>\sqrt3$. Between consecutive anchors sits a suspension-bridge-type profile
(dyadic $M$-midpoint recursion in the value variable). There $\mathbb B/\Phi\approx1.25726$ at $x=1$, $\approx1.28545$ at $a_2$, and
$\to1.2861125$ at $\sqrt3$. Also $\mathbb B'(1^-)\approx-0.36$ and $\mathbb B'(1^+)\approx-0.74$.
**Conjecture:** $c=\sup_m\sup_y 2^{-m}/D_m\approx1.2861124774389$, which lies inside $[\text{L},\text{U}]$.

Failed or abandoned routes:
- [failed] an $x$-grid policy iteration (its linear systems are singular at $\tau\to0$);
- [failed] an iteration with frozen $c$ (overshoots to 1.286158, and is not a valid bound);
- [failed] an LP with $\Phi$-affine pieces (its sampled optimum fell below L, because of fourth-order failure at small $\tau$);
- [failed] minima of simple explicit supersolutions ($\widetilde{\mathbb B}$, $K\Phi$, shifts of the paper's supersolution): these do not beat the paper's $2.396$.

## 5. Claim (3) [proved; uses only F2, F6]

*Claim:* there are no $\alpha,\beta$ and nondegenerate $J\subset(0,\sqrt3)$ with $\mathbb B=\alpha\Phi+\beta$ on $J$.

*Proof.* $\mathbb B$ is nonincreasing (by definition) and strictly decreasing on $[0,\infty)$ (F6), while $\Phi$ is strictly decreasing.
Hence $\alpha>0$. Take $x\in\operatorname{int}J$ and $\tau>0$ so small that $X(x,\pm\tau)\in J$. By (F2), $\Phi(x)\ge\frac12h(\tau)$,
with $h$ as in (F8). Now $h(0)=2\Phi(x)$ and $h'(\tau)=E(1-\tau^2)^{-3/2}q(\tau)$, where
$q=2\sinh w-2x\tau\cosh w=2x\tau^3(1-\frac{x^2}3)+O(\tau^5)$, which is $>0$ for small $\tau$ because $0<x<\sqrt3$.
So $h(\tau)>2\Phi(x)$ for small $\tau>0$, a contradiction. $\square$
(The same computation shows that $\Phi$ itself fails the Bellman inequality at every $x\in(0,\sqrt3)$.)

## 6. Files (Phase 1)

`blind_code/`:
- `chain_cert.py`: certificate L.
- `ub_verify.py`, `ub_design.json`, `ub_verify.log`: certificate U.
- `ub_design.py`, `ub_freeze.py`, `ub_explore.py`: float design of U.
- `explore1.py`–`explore4.py`, `inspect_lb.py`, `vi_levels.py`, `vi_tildeB.py`, `vi_tildeB_xc.py`, `chain.py`: numerics.
- `lp_design.py`: the failed LP.

Requires `python-flint`, `numpy`, `scipy`.

---

## 7. Phase 2: comparison with `constructor_A.md` (read only after §0–6 were written)

What I consulted:
- `constructor_A.md`;
- `code_A/upper_verify.py`, read in full.

What I replayed: `check_lower.py rf2f.npz` and `upper_verify.py rf2f.npz 21 14 192`, on a copy of `code_A/` in `/tmp`, so that nothing
was written to the repository. The md5 sums of `rf2f.npz`, `lower_rigorous.py`, `check_lower.py` and `upper_verify.py` match the constructor's list.

Not opened: `NOTE.md`, `AUDIT.md`, `audit_hostile.md`.

### 7.1 Claim (1): $c\ge1.286112477243$ (no computer-assisted input)

**Their method.** A grid-based rigorous lower iteration on nodes with stored moves:
- a landing bound from the concavity of $V_{\mathbb B}=\mathbb B\circ\Phi^{-1}$ (their Lemma 3.1);
- Bellman, monotone and concave-hull steps, with directed rounding;
- the conclusion $c\ge w_k/\Phi(\xi_k)$ via (F4) and (F5).

**Soundness.** I checked Lemma 3.1, the three sweep steps and the conclusion: they are sound. The facts used are non-computer-assisted.
The replay reproduces `c >= 1.286112477243329` (191 sweeps from the initial state; the stored values are dominated by the replay). I did not review the code of `lower_rigorous.py`.

**Comparison.** My §2 certificate proves the stronger $c\ge1.286112477438929$ (by $+1.96\cdot10^{-10}$), with a different
and much shorter argument: 9 explicit splits. Their best node, 1.7310625, lies within $2\cdot10^{-5}$ of my anchor $a_6=1.7310400$.

**Verdict (1): VALID** (level 1). The independent reconstruction succeeded and agrees.

### 7.2 Claim (2): $c\le1.286114748407$, conditional on (CA)

**Their method.**
- $W$ is a lower function, piecewise linear in $t=\Phi(x)$, built from the claim-(1) certificate, with $W\le\mathbb B$ and $W\circ\Phi^{-1}$ certified concave.
- The candidate supersolution is the dilation $U(x)=W(\lambda x)$, $\lambda=1-2^{-21}$.
- Reduction: nonnegative triples suffice (their Lemma 1.1), and the Bellman inequality for $U$ is equivalent to $D(y,\tau)\ge0$ with $m=y/\sqrt{1+\varepsilon\tau^2}$.
- Automatic regions: $y\le1$ and $y\ge\sqrt3$.
- Small $\tau$ (their Lemmas 4.4 and 4.5): the dilation gives a strict margin for every concave $W\circ\Phi^{-1}$.
- Elsewhere: box tests, either monotone or second-order Taylor with affine-in-$t$ bounding lines, including a min-of-lines test.

**What I checked.**
- *Logic.* I checked their Lemmas 1.1, 4.1(a)–(d) (including the junction at $\Phi(1)$), 4.2 (I re-derived $M_\lambda=y/\sqrt{1+\varepsilon\tau^2}$), 4.3, 4.4 and 4.5,
  and the final step $c\le c_W\Phi(\mathrm{lo}(\lambda\sqrt3))/\Phi(\sqrt3)$. All are correct.
- *Code.* I reviewed all of `upper_verify.py` and found no error:
  - the upper bounds on $[0,1]$ (`Wup`, `upper_line`) are extended chords of a concave function. Such extensions need exact (two-sided) endpoint values;
    these come from Lemma 1.2 (lower) plus (CA) (upper). This is exactly the computer-assisted dependence the constructor declares.
  - `Wlow`, `lower_line` and `lower_lines` enumerate cells conservatively.
  - `ranges` uses the left child's minimum $\sqrt{y^2-1}$ at $\tau=1/y$.
  - the Taylor remainder and all second derivatives are correct (I re-derived $m_{tt}$, $a_{tt}$, $b_{tt}$).
  - `lemma_tau0`, the coverage of $\tau$-edges and strips, and `cbound` are correct.
- *Replay.* `VERIFIED: U = W(lam x) is a supersolution; rigorous upper bound  c <= 1.286114748407`: 329,369 boxes (1,090 monotone, 164,900 Taylor), 0 failures.
- *Independent numerics.*
  - The conjectured value $c\approx1.2861124774389$ (§4) lies $2.27097\cdot10^{-6}$ below $c_+$. That is the dilation cost
    $c\,(1-\lambda)\sqrt3\,e^{-3/2}/\Phi(\sqrt3)=2.27116\cdot10^{-6}$ minus $c-c_W\approx2\cdot10^{-10}$, as it should be if the conjecture holds.
  - At all 9 points $x\in[1,1.73]$ of their enclosure table (their §5.1), my level-15 lower values for $\mathbb B$ lie below their rigorous upper
    bounds $W(\lambda x)$, and at most $1.23\cdot10^{-6}$ below their lower bounds $W(x)$ (`blind_code/phase2_crosscheck.py`).
- *Dependency to note.* The upper bound also needs $W\le\mathbb B$, which enters their Lemma 4.3 and the junction step. So it depends on the correctness of the
  claim-(1) certificate code, which I replayed but did not review.

**What I could not do.** I could not reconstruct an upper bound of this sharpness independently. My own certified bound is
$c\le1.3007107$ (§3, unconditional), which contains theirs.

**Verdict (2): INCONCLUSIVE** (level 1). I could not reconstruct it at the claimed sharpness, and no problem was found.
The smallest missing piece for an independent VALID is a second, independently implemented upper certificate with value $\le1.286114748407$. A re-implementation of the dilation check would do.

**Remark on (CA).** Item R of §4 indicates that replacing $\mathbb B$ by $\widetilde{\mathbb B}$ on $[0,1]$ does not change the constant.
Their own estimate that dropping (CA) fails by about $10^{-3}$ concerns extending the first segment, not $\widetilde{\mathbb B}$. So running their
verifier with upper lines above $\widetilde{\mathbb B}$ on $[0,1]$ (non-computer-assisted) may well make claim (2) unconditional. Untested.

### 7.3 Claim (3)

Their Proposition 2.2 uses the same argument as my §5: $\alpha>0$ from strict monotonicity, and the sign of $h'$ at small $\tau$, a localized
version of the paper's §2.6 computation. The details agree.

**Verdict (3): VALID** (level 1).

### 7.4 Agreement of bounds and structure

| | lower | upper |
|---|---|---|
| mine (Phase 1) | 1.286112477438929 (non-computer-assisted inputs) | 1.3007107 (unconditional) |
| constructor A | 1.286112477243 (non-computer-assisted inputs) | 1.286114748407 (conditional on CA) |

- The bounds are consistent. Their interval contains my lower bound; my interval contains their upper bound.
  The intersection is $[1.286112477438929,\,1.286114748407]$.
- The structures agree.
  - My anchors $a_2,\dots,a_5$ sit at the right ends of their primary intervals $J_1,J_3,J_5,J_6$ (their §5.3).
  - My splits $y_2,\dots,y_5$ sit at the upper ends of the matching Gaussian-zone ranges of $x_+$.
  - Both agree to within $7\cdot10^{-5}$, which is below their survey's node spacing. ($a_5$ and $y_5$ lie just beyond the ranges listed for $J_6$.)
  - Their $x_-$ values on $J_3,J_5,J_6$ (1.40749, 1.63338, 1.70946) equal $a_2,a_3,a_4$ to within $2\cdot10^{-5}$.
  - Their $\mathbb B/\Phi$ table agrees with my §4 values: 1.25726 at $x=1$, rising to 1.2861125 at $\sqrt3$.

### 7.5 Addenda to Phase 1 (numerical, written after reading `constructor_A.md`)

- The level-15 lower iteration, still running when Phase 1 was written, finished at 1.2861124508432. Like level 14, it stopped at the
  1999-sweep cap. It extends the §4 table and stays below the chain value.
- A clarification of §4: the lower iteration uses the bridge on $[\frac12,1]$ only as lower data, $\mathbb B\ge1-\mathbb A^{-1}$. That direction is
  elementary (constructor's Lemma 1.2), so the §4 lower values do not depend on (CA).

### 7.6 Verdicts (level 1)

| claim | verdict |
|---|---|
| (1) $c\ge1.286112477243$ (non-computer-assisted inputs) | **VALID** |
| (2) $c\le1.286114748407$ (conditional on CA) | **INCONCLUSIVE**: no error found, not independently reconstructed at this sharpness |
| (3) no $\alpha\Phi+\beta$ piece on $(0,\sqrt3)$ | **VALID** |

Recorded here, as the task instructed; `AUDIT.md` was not edited.

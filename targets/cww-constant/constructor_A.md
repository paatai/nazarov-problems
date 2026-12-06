# Constructor A — target `cww-constant` (P135-Q1, P135-Q2)

First pass, written without reading any other constructor's file. Precise statements and notation: `NOTE.md` §2.
Tags: [proved] / [proved, computer-assisted] / [conditional on X] / [numerical] / [failed]. Per `targets/ROLES.md`, nothing
here counts as proved until a hostile audit and a blind reconstruction have been done. "Proved" therefore means "complete
argument written down, awaiting audit".

## 0. Results at a glance

| # | Statement | Tag |
|---|-----------|-----|
| T1 | $c \ge c_- := 1.286112477243$ | [proved, computer-assisted]; uses only paper facts P1–P4 (none of them computer-assisted) |
| T2 | $c \le c_+ := 1.286114748407$ | [proved, computer-assisted], [conditional on P5 = the paper's computer-assisted identity $\mathbb B=1-\mathcal A^{-1}$ on $[0,1]$] |
| T1+T2 | $1.286112477243\le c\le 1.286114748407$ (width $2.3\cdot10^{-6}$; the previous rigorous range was $[1.2573,\,2.3956]$) | as above |
| P2.2 (C1) | $\mathbb B$ is not of the form $\alpha\Phi+\beta$ on any open subinterval of $(0,\sqrt3)$ | [proved] |
| C2.3 | $\mathbb B/\Phi$ is strictly increasing on $(-\infty,\sqrt3]$; $\mathbb B<c\Phi$ on $(-\infty,\sqrt3)$; $\sqrt3$ is the least $x_0$ with $\mathbb B=c\Phi$ on $[x_0,\infty)$ | [proved] |
| P2.4 (C5) | $\mathbb B(x)\le e^{-x^2/2}$ for $x\ge0$; hence $c\le e^{-3/2}/\Phi(\sqrt3)=2.13815\ldots$ | [proved] (superseded by T2, but elementary) |
| T5 (Q2) | An explicit function $W$ (stored certificate) satisfies $W(x)\le\mathbb B(x)\le W((1-2^{-21})x)$ for all $x$, hence $0\le\mathbb B-W\le 3.72\cdot10^{-7}$ on $\mathbb R$ | [proved, computer-assisted], [conditional on P5] |
| S (Q2) | Structure of $\mathbb B$ on $(1,\sqrt3)$: smooth "long-jump" intervals joined by suspension-bridge cascades (§5.3) | [numerical] |

The exact value of $c$ is not determined (§8).

## 1. Setting and facts used from the paper

Notation as in `NOTE.md` §2: $M[a,b]=\frac{a+b}{\sqrt{4+(a-b)^2}}$, $X(x,\tau)=\frac{x+\tau}{\sqrt{1-\tau^2}}$,
$\Phi(x)=\int_x^\infty e^{-y^2/2}dy$, $\Psi=\Phi^{-1}$, $G(z)=e^{-z^2/2}=-\Phi'(z)$. For a function $B$ we write $V_B=B\circ\Psi$,
a function of $t=\Phi(x)\in(0,\sqrt{2\pi})$. Large $x$ corresponds to small $t$. The "Bellman inequality at $(x,\tau)$" is
$B(x)\ge\frac12[B(X(x,\tau))+B(X(x,-\tau))]$. A triple $x_-,x,x_+$ has the form $x_\pm=X(x,\pm\tau)$ iff $x=M[x_-,x_+]$.

Facts from Nazarov–Vasyunin–Volberg (arXiv:2204.01336; section numbers of `data/src/P135/ChWW.tex`), with the hypotheses used.

- **P1** (§2.2–2.3, least supersolution). Let $U:\mathbb R\to[0,\infty)$ satisfy $U\ge1$ on $(-\infty,0]$ and the Bellman
  inequality at every $x\in\mathbb R$, $|\tau|<1$. Then $\mathbb B\le U$. The proof is an induction on the number of Haar
  levels of a finite Haar sum $f$ with $\|Sf\|_\infty<1$: splitting off $a h_I$ and rescaling the two halves by
  $\sqrt{1-a^2}$ gives exactly the triple $X(x,\pm a)$. It is combined with §2.2: the supremum defining $\mathbb B$ may be taken over such $f$.
  Continuity of $U$ is not needed. Separately, $\mathbb B$ itself satisfies the Bellman inequality: concatenate near-extremal functions for
  $X(x,\pm\tau)$ on the two halves of $I$, scaled by $\sqrt{1-\tau^2}$ and shifted by $\mp\tau h_I$.
- **P2** (§2.4). $V_{\mathbb B}$ is concave on $(0,\sqrt{2\pi})$, and $\mathbb B/\Phi$ is non-decreasing on $\mathbb R$.
- **P3** (§2.5). $\mathbb B$ is continuous and strictly decreasing on $[0,\infty)$; $\mathbb B(x)\le 1/(1+x^2)$ for $x\ge0$
  (so $V_{\mathbb B}(0+)=0$). Also $\mathbb B(1)=\frac12$: "$\le$" from $1/(1+x^2)$, "$\ge$" from $f=h_I$.
- **P4** (§2.6). $\Phi$ satisfies the Bellman inequality at every $x\ge\sqrt3$ and every $\tau$; $\mathbb B=c\Phi$ on
  $[\sqrt3,\infty)$, where $c=\mathbb B(\sqrt3)/\Phi(\sqrt3)$.
- **P5** (§2.7, computer-assisted in the paper). $\mathbb B=1-\mathcal A^{-1}$ on $[0,1]$. In particular
  $\mathbb B(\mathcal A(k/2^n))=1-k/2^n$ for $0\le k\le 2^{n-1}$. The inequality "$\ge$" is elementary (Lemma 1.2). Only "$\le$" (upper bounds for
  $\mathbb B$ on $[0,1]$) is the computer-assisted part. It is used only in T2 and T5.

**Lemma 1.1** (nonnegative triples suffice) [proved]. Let $U$ be non-increasing, $U=1$ on $(-\infty,0]$, $0\le U\le1$. If
the Bellman inequality holds at all $(x,\tau)$ with $X(x,\pm\tau)\ge0$, then it holds at all $(x,\tau)$.

*Proof.* For $x\le0$ the left side is $1$ and the right side is at most $1$. Let $x>0$, $\tau>0$ (the case $\tau<0$ is symmetric) and $X(x,-\tau)<0$.
Since $\tau\mapsto X(x,-\tau)$ is continuous with $X(x,0)=x>0$, there is $\tau'\in(0,\tau)$ with $X(x,-\tau')=0$. Now
$\partial_\tau X(x,\tau)=(1+x\tau)(1-\tau^2)^{-3/2}>0$, so $X(x,\tau')<X(x,\tau)$. Hence
$\frac12[U(X(x,-\tau))+U(X(x,\tau))]=\frac12[1+U(X(x,\tau))]\le\frac12[U(0)+U(X(x,\tau'))]\le U(x)$. $\square$

**Lemma 1.2** (bridge lower bounds) [proved]. $\mathbb B(\mathcal A(k/2^n))\ge 1-k/2^n$ for all $n\ge1$, $0\le k\le2^{n-1}$.

*Proof.* Induction on $n$. For $n=1$: $\mathbb B(0)=1$ and $\mathbb B(1)\ge\frac12$. For $t=k/2^n$ with $k$ odd,
$\mathcal A(t)=M[\mathcal A(t-2^{-n}),\mathcal A(t+2^{-n})]$, so this is a Bellman triple. Since $\mathbb B$ satisfies the Bellman inequality
(P1, last sentence), $\mathbb B(\mathcal A(t))\ge\frac12[(1-t+2^{-n})+(1-t-2^{-n})]=1-t$. $\square$

## 2. Elementary statements

**Lemma 2.1** (the $h'$ identity) [proved]. Let $y>0$, $\varepsilon\ge0$, and for $0\le\tau<1$ set
$m=y/\sqrt{1+\varepsilon\tau^2}$, $a=X(y,-\tau)$, $b=X(y,\tau)$, and
$h(\tau)=\Phi(m)-\frac12[\Phi(a)+\Phi(b)]$. Then $h(0)=0$ and
$$h'(\tau)=y\tau e^{-y^2/2}P(\tau),\qquad P=\varepsilon e^{(y^2-m^2)/2}(1+\varepsilon\tau^2)^{-3/2}-e^{-p}\tau^2(1-\tau^2)^{-5/2}\Big[\cosh q-\frac{y^2\varphi(q)}{3(1-\tau^2)^2}\Big],$$
where $p=\frac{\tau^2(1+y^2)}{2(1-\tau^2)}$, $q=\frac{y\tau}{1-\tau^2}$, and $\varphi(q)=\sum_{n\ge1}\frac{6n\,q^{2n-2}}{(2n+1)!}=\frac{3(q\cosh q-\sinh q)}{q^3}\ge1$.

*Proof.* $m'=-y\varepsilon\tau(1+\varepsilon\tau^2)^{-3/2}$, $a'=(y\tau-1)(1-\tau^2)^{-3/2}$, $b'=(1+y\tau)(1-\tau^2)^{-3/2}$.
With $E=\exp(-\frac{y^2+\tau^2}{2(1-\tau^2)})$ one has $G(a)=Ee^{q}$ and $G(b)=Ee^{-q}$. Hence
$h'=G(m)\,y\varepsilon\tau(1+\varepsilon\tau^2)^{-3/2}+(1-\tau^2)^{-3/2}E\,[y\tau\cosh q-\sinh q]$.
Since $y\tau=q(1-\tau^2)$ and $\sinh q-q\cosh q=-\frac{q^3}{3}\varphi(q)$, we get
$y\tau\cosh q-\sinh q=-q\tau^2[\cosh q-\frac{y^2\varphi(q)}{3(1-\tau^2)^2}]$. Finally factor out
$G(y)=e^{-y^2/2}$, using $G(m)=G(y)e^{(y^2-m^2)/2}$ and $E=G(y)e^{-p}$. $\square$

The identity was checked against high-precision numerical differentiation (`code_A/upper_selftest2.py`: relative error $<10^{-20}$ at 20 random points).

**Proposition 2.2** (C1) [proved]. There is no open interval $I\subset(0,\sqrt3)$ and no $\alpha,\beta$ with $\mathbb B=\alpha\Phi+\beta$ on $I$.

*Proof.* Suppose there were. $\mathbb B$ is strictly decreasing (P3) and $\Phi$ is decreasing, so $\alpha>0$. Fix $x_0\in I$. For small
$\tau>0$ the points $X(x_0,\pm\tau)$ lie in $I$. The Bellman inequality for $\mathbb B$ then gives $h_0(\tau)\ge0$, where $h_0$ is $h$ of Lemma 2.1 with
$y=x_0$, $\varepsilon=0$. But with $\varepsilon=0$, as $\tau\to0^+$ we have $P(\tau)=-\tau^2(1-x_0^2/3+o(1))<0$ (because $x_0<\sqrt3$). So $h_0'<0$ on some
$(0,\tau_1)$, and $h_0(\tau)<h_0(0)=0$ there. Contradiction. $\square$

This is §2.6's computation, localized. It shows that $V_{\mathbb B}$ is affine on no subinterval of $(\Phi(\sqrt3),\Phi(0))$.

**Corollary 2.3** [proved]. (a) $\mathbb B/\Phi$ is strictly increasing on $(-\infty,\sqrt3]$. (b) $\mathbb B(x)<c\Phi(x)$ for $x<\sqrt3$.
(c) $\sqrt3$ is the smallest $x_0$ such that $\mathbb B=c\Phi$ on $[x_0,\infty)$.

*Proof.* (a) On $(-\infty,0]$ the ratio is $1/\Phi$, which is strictly increasing. On $[0,\sqrt3]$ it is non-decreasing (P2). If it were constant on some
$[x_1,x_2]$ with $x_1<x_2$, then $\mathbb B=\alpha\Phi$ there, contradicting Proposition 2.2. (b) follows from (a) and $\mathbb B(\sqrt3)/\Phi(\sqrt3)=c$. (c) follows from (b). $\square$

**Proposition 2.4** (C5) [proved]. $\mathbb B(x)\le e^{-x^2/2}$ for $x\ge0$. Hence $c\le e^{-3/2}/\Phi(\sqrt3)=2.13815\ldots$

*Proof.* Let $f$ be a finite Haar sum with $\int f=0$, $\|Sf\|_\infty\le1$, and let $f_n$, $S_nf$ be its partial sums (dyadic martingale). For $\lambda>0$
put $E_n=\exp(\lambda f_n-\frac{\lambda^2}{2}(S_nf)^2)$. Passing from $n$ to $n+1$ on an atom $J$ adds $a_Jh_J$, so the conditional expectation multiplies $E_n$ by
$\cosh(\lambda a_J)e^{-\lambda^2a_J^2/2}\le1$. Thus $\int E_N\le E_0=1$. On $\{f\ge x\}$ we have $E_N\ge e^{\lambda x-\lambda^2/2}$, so
$\mu\{f\ge x\}\le e^{-\lambda x+\lambda^2/2}$. Take $\lambda=x$. General $f$ reduce to finite sums (§2.2). Finally $c=\mathbb B(\sqrt3)/\Phi(\sqrt3)$. $\square$

## 3. The lower bound T1 [proved, computer-assisted]

**Theorem 1.** $c\ge 1.286112477243$.

### 3.1 Certificate and invariant
Nodes are $0=\xi_0<\xi_1<\dots<\xi_{K}$. The bridge nodes are $\xi=\mathrm{lo}(\mathcal A(k/2^{12}))$, $k=0..2^{11}$, with exact dyadic values
$1-k/2^{12}$. The grid nodes lie in $(1,2.4]$. Each node carries a float $w_k$. There is also a virtual node $t=0$ with value $0$.
**Invariant (I):** $w_k\le\mathbb B(\xi_k)$ for all $k$, and $k\mapsto w_k$ is non-increasing.
Initially (I) holds: use Lemma 1.2 and monotonicity of $\mathbb B$ ($\mathrm{lo}(\cdot)\le$ the true node), and set grid values to $0$.

**Lemma 3.1** (landing bound) [proved]. Assume (I). Let $X\le\bar X$, and set $T_k=\Phi(\xi_k)$.
- If $\bar X\le0$, then $\mathbb B(X)=1$.
- If $\xi_k\le\bar X<\xi_{k+1}$, let $\lambda=\frac{\Phi(\bar X)-T_{k+1}}{T_k-T_{k+1}}\in[0,1]$. For any $\lambda_\ell\le\lambda$ and $\mu_\ell\le1-\lambda_\ell$ with $\lambda_\ell,\mu_\ell\ge0$,
  $$\mathbb B(X)\ge\lambda_\ell w_k+\mu_\ell w_{k+1}.$$
- Beyond the last node, $\mathbb B(X)\ge\lambda_\ell w_K$ for any $0\le\lambda_\ell\le\Phi(\bar X)/T_K$.

*Proof.* First, $\mathbb B(X)\ge\mathbb B(\bar X)$. For the middle case, concavity of $V_{\mathbb B}$ (P2) gives
$\mathbb B(\bar X)\ge\lambda w_k+(1-\lambda)w_{k+1}$. Writing $\lambda=\lambda_\ell+\delta$,
$\lambda w_k+(1-\lambda)w_{k+1}=\lambda_\ell w_k+(1-\lambda_\ell)w_{k+1}+\delta(w_k-w_{k+1})\ge\lambda_\ell w_k+\mu_\ell w_{k+1}$, using $w_k\ge w_{k+1}\ge0$.
For the last case: $V_{\mathbb B}$ is concave with $V_{\mathbb B}(0+)=0$ (P3), so $V_{\mathbb B}(t)\ge(t/T_K)V_{\mathbb B}(T_K)$ for $t\le T_K$. $\square$

**One sweep** (`lower_rigorous.Certificate.sweep`) consists of three steps.
- (i) Bellman step. For every grid node $\xi$ and every stored move $\tau$: compute $\bar X_\pm=\mathrm{hi}(X(\xi,\pm\tau))$ in arb, form the Lemma 3.1 bounds $L_\pm$,
  and set $w\leftarrow\max(w,\mathrm{dn}(\frac12\,\mathrm{dn}(L_++L_-)))$. This is valid by the Bellman inequality for $\mathbb B$.
- (ii) Monotone step. Set $w_k\leftarrow\max_{j\ge k}w_j$. Valid since $\mathbb B$ is non-increasing.
- (iii) Hull step. Compute the upper concave hull of the points $(T_k,w_k)$ as a float choice. For each non-vertex $k$ between hull vertices $j<k<l$, set
  $w_k\leftarrow\max(w_k,\mathrm{dn}(\lambda_\ell w_j+(1-\lambda_\ell)w_l))$ with $\lambda_\ell=\mathrm{dn}(\mathrm{dn}(T^{lo}_k-T^{hi}_l)/\mathrm{up}(T^{hi}_j-T^{lo}_l))$.
  This is valid by concavity, as in Lemma 3.1. The monotone step is then applied again.

Each step maps data satisfying (I) to data satisfying (I). By induction every iterate satisfies (I).

**Conclusion.** For a node $\xi_k\le\sqrt3$, $c\ge\mathbb B(\xi_k)/\Phi(\xi_k)\ge w_k/T^{hi}_k$ by P2 and P4. For nodes $\ge\sqrt3$ the same holds with equality in P4.
The certificate gives $\max_k\mathrm{dn}(w_k/T_k^{hi})=1.286112477243329$ at $\xi=1.7310625$.

### 3.2 Rounding conventions (what "rigorous" means here)
- $\Phi$, $\sqrt{\cdot}$ and the bridge $\mathcal A(k/2^n)$ are evaluated as arb balls (python-flint 0.9.0, 128-bit). $\mathrm{lo}(\cdot)$ and $\mathrm{hi}(\cdot)$ take the ball
  endpoint, convert it to float, and move it one ulp outward (`nextafter`).
- Float operations on the $w$'s are each followed by $\mathrm{dn}(y)=\mathrm{nextafter}(\mathrm{fl}(y),-\infty)$. Under IEEE round-to-nearest, this is $\le$ the exact result of that single operation.
- All grid nodes, moves $\tau$, and values are floats, hence exact rationals.
- Grid and moves are arbitrary inputs. They are selected by non-rigorous float code (`solver2.py`, `refine.py`, `finalize.py`), but every choice yields a valid bound.

### 3.3 The computation
- Pipeline: float value iteration with kink-landing candidate moves on 3200 grid points (`solver2.py`), then the rigorous certificate (`lower_rigorous.py`): $c\ge1.286111416612$.
- Adaptive refinement (`refine.py`) inserts nodes at the worst off-grid Bellman violations of the interpolant and re-selects moves. After five rounds the
  bound saturates at $c\ge1.286112477243$.
- The final certificate `code_A/rf2f.npz` stores everything needed to replay it:
  - 2049 bridge nodes and 5600 grid nodes;
  - 12 moves per grid node (67,200 in total);
  - the grid, the moves, and the resulting values.
- `check_lower.py rf2f.npz` replays it from the initial state (191 sweeps). The replayed values dominate the stored ones (`True`), which proves $w_k\le\mathbb B(\xi_k)$ for the stored $w$.
- Float values of the plain solver were $1.2860557$ (400 grid points), $1.28611075$ (1600) and $1.28611142$ (3200). The certified values were $1.286110751$ (1600) and $1.286111417$ (3200). Refinement and re-selection of moves then gave $1.286112460$ and finally $1.2861124772$.

## 4. The upper bound T2 [proved, computer-assisted; conditional on P5]

**Theorem 2.** $c\le 1.286114748407$.

### 4.1 The comparison function $W$
Take the PL nodes $1=\xi_0<\xi_1<\dots<\xi_N=x_v$, which are certificate grid nodes up to the node $x_v=1.7310625$ of maximal certified ratio, with $\omega_0=\frac12$ and $\omega_k=w_k$.
Nodes whose concavity cannot be certified are deleted. Deleting a node replaces two chords by one lower chord, so $W\le\mathbb B$ is preserved. 3035 nodes remain.

Define
- $W=1$ on $(-\infty,0]$;
- $W=\mathbb B$ on $[0,1]$ (by definition; numerically $1-\mathcal A^{-1}$ via P5);
- on $[1,x_v]$, $V_W$ is the piecewise-linear interpolation, in $t$, of the points $(\Phi(\xi_k),\omega_k)$;
- $W=c_W\Phi$ on $[x_v,\infty)$, with $c_W=\omega_N/\Phi(x_v)=1.286112477243329\ldots$

**Lemma 4.1** [proved, computer-assisted for (b)].
(a) $W\le\mathbb B$ on $\mathbb R$.
(b) $V_W$ is concave and non-decreasing on $(0,\sqrt{2\pi})$.
(c) $W\le c_W\Phi$ on $\mathbb R$.
(d) $W$ is continuous and non-increasing.

*Proof.*
- (a) On $[1,x_v]$: each $\omega_k\le\mathbb B(\xi_k)$ and $V_{\mathbb B}$ is concave, so the chords lie below $V_{\mathbb B}$. On $[x_v,\infty)$:
  $c_W\le\mathbb B(x_v)/\Phi(x_v)\le\mathbb B(x)/\Phi(x)$ by P2.
- (b) The PL part needs two checks:
  - the slopes $s_k=(\omega_{k+1}-\omega_k)/(\Phi(\xi_{k+1})-\Phi(\xi_k))$ strictly increase in $k$;
  - $c_W>s_{N-1}$, which is the junction at $x_v$.

  Both are certified in arb (`prepare_W`). On $t\ge\Phi(1)$, $V_W=V_{\mathbb B}$ is concave by P2. For the junction at $t_1=\Phi(1)$:
  $$s_0=\frac{\frac12-\omega_1}{t_1-\Phi(\xi_1)}\ \ge\ \frac{V_{\mathbb B}(t_1)-V_{\mathbb B}(\Phi(\xi_1))}{t_1-\Phi(\xi_1)}\ \ge\ V_{\mathbb B}'(t_1^-)\ \ge\ V_{\mathbb B}'(t_1^+)=V_W'(t_1^+).$$
  The first step uses $\omega_1\le\mathbb B(\xi_1)$ and $\mathbb B(1)=\frac12$, the second and third use concavity. So the left slope at $t_1$ is at least the right slope.
  Monotonicity is clear, and the flat piece $V_W=1$ on $t\ge\Phi(0)$ keeps concavity because the slopes are $\ge0$.
- (c) $V_W$ is concave and equals $c_Wt$ near $t=0$, so it lies below that line.
- (d) is clear. $\square$

### 4.2 Dilation
Let $\lambda=1-2^{-p}$, $\varepsilon=\lambda^{-2}-1$, and $U(x)=W(\lambda x)$. If $U$ satisfies the Bellman inequality everywhere, then by P1
$\mathbb B\le U$ and
$$c=\frac{\mathbb B(\sqrt3)}{\Phi(\sqrt3)}\le\frac{W(\lambda\sqrt3)}{\Phi(\sqrt3)}=\frac{c_W\Phi(\lambda\sqrt3)}{\Phi(\sqrt3)}\qquad(\lambda\sqrt3\ge x_v).$$
The code evaluates $\Phi$ at $\mathrm{lo}(\lambda\sqrt3)$, which is valid because $W$ is non-increasing. For $p=21$ this is $1.2861147484065887$.

**Lemma 4.2** (reduction) [proved]. $U$ satisfies the Bellman inequality everywhere iff
$$D(y,\tau):=W\Big(\frac{y}{\sqrt{1+\varepsilon\tau^2}}\Big)-\tfrac12\big[W(X(y,-\tau))+W(X(y,\tau))\big]\ge0$$
for all $y>0$ and $0\le\tau<\min(1,y)$.

*Proof.* By Lemma 1.1 it suffices to consider nonnegative triples $x=M[x_-,x_+]$. Put $a=\lambda x_-$, $b=\lambda x_+$. Then
$\lambda x=\lambda M[a/\lambda,b/\lambda]=\frac{a+b}{\sqrt{4+(b-a)^2/\lambda^2}}=:M_\lambda[a,b]$. Parametrize $a=X(y,-\tau)$, $b=X(y,\tau)$ with $y=M[a,b]$.
Then $a+b=2y/\sqrt{1-\tau^2}$ and $b-a=2\tau/\sqrt{1-\tau^2}$, so $M_\lambda[a,b]=y/\sqrt{1-\tau^2+\tau^2/\lambda^2}=y/\sqrt{1+\varepsilon\tau^2}=:m$. $\square$

**Lemma 4.3** (automatic regions) [proved]. $D\ge0$ if $y\le1$ or $y\ge x^*:=\mathrm{up}(\sqrt3)$.

*Proof.* $m\le y$ and $W$ is non-increasing, so $W(m)\ge W(y)$.
- If $y\le1$: $W(y)=\mathbb B(y)\ge\frac12[\mathbb B(a)+\mathbb B(b)]\ge\frac12[W(a)+W(b)]$, by the Bellman inequality for $\mathbb B$ and Lemma 4.1(a).
- If $y\ge x^*>\sqrt3>x_v$: $W(y)=c_W\Phi(y)\ge\frac{c_W}2[\Phi(a)+\Phi(b)]\ge\frac12[W(a)+W(b)]$, by P4 and Lemma 4.1(c). $\square$

**Lemma 4.4** (supporting line) [proved]. If $\Phi(m)\ge\frac12[\Phi(a)+\Phi(b)]$, then $D(y,\tau)\ge0$.

*Proof.* Let $s\ge0$ be a supergradient of the concave non-decreasing $V_W$ at $\Phi(m)$ (Lemma 4.1(b)). Then
$\frac12[V_W(\Phi(a))+V_W(\Phi(b))]\le V_W(\Phi(m))+s(\frac12[\Phi(a)+\Phi(b)]-\Phi(m))\le V_W(\Phi(m))$. $\square$

**Lemma 4.5** (small $\tau$) [proved]. Let $1\le y_0\le y\le y_1$ and $0<\tau\le\tau_h<1$. With $q_h=y_1\tau_h/(1-\tau_h^2)$,
$$P(\tau)\ \ge\ \varepsilon(1+\varepsilon\tau_h^2)^{-3/2}-\tau_h^2(1-\tau_h^2)^{-5/2}\max\big(0,\cosh q_h-y_0^2/3\big).$$
So if the right side is $>0$, then $h(\tau)>0$ for $\tau\in(0,\tau_h]$ and $D\ge0$ there by Lemma 4.4.

*Proof.* In Lemma 2.1, $e^{(y^2-m^2)/2}\ge1$, $e^{-p}\le1$, $\varphi\ge1$, $(1-\tau^2)^{-2}\ge1$, and all factors are monotone in $\tau$ and $y$. So the bracket is at most
$\cosh q_h-y_0^2/3$. Then $h'=y\tau e^{-y^2/2}P>0$ and $h(0)=0$. $\square$

`lemma_tau0` finds the largest $\tau_0$ on a $2^{-30}$ grid for which the right side is certified $>0$ in arb, strip by strip.

### 4.3 Box certification of $D\ge0$ on $(1,x^*)\times[\tau_0,1)$
The range $[1,x^*]$ is cut into 192 strips in $y$. Each strip has $\tau$-edges $\tau_0,2\tau_0,\dots,\frac12,\frac34,\dots,\frac{31}{32},1$. Boxes are bisected
depth-first, and a box fails at depth $>60$ or beyond $2\cdot10^6$ boxes per strip. Over a box $[y_0,y_1]\times[t_0,t_1]$, monotonicity of
$m$ (increasing in $y$, decreasing in $\tau$), of $b$ (increasing in both), and of $a$ (increasing in $y$, minimal at $\tau=1/y$ with value $\sqrt{y^2-1}$) gives
rigorous ranges $[m_{lo},m_{hi}]$, $a\ge a_{lo}$, $b\ge b_{lo}$. The endpoint maps are evaluated in arb.
A box is accepted by either of two tests.
1. **Monotone test.** $W_{low}(m_{hi})-\frac12[W_{up}(a_{lo})+W_{up}(b_{lo})]\ge0$, using $D\ge W(m_{hi})-\frac12[W(a_{lo})+W(b_{lo})]$.
2. **Taylor test** ($t_1<1$). Take affine-in-$t$ functions $\ell_L,\ell_A,\ell_B$ with
   - $\ell_L(\Phi(z))\le W(z)$ on the $m$-range,
   - $\ell_A\ge V_W$ on the $a$-range and $\ell_B\ge V_W$ on the $b$-range.

   Then $D\ge g:=\ell_L(\Phi(m))-\frac12[\ell_A(\Phi(a))+\ell_B(\Phi(b))]$, and $g$ is smooth on the box. Its bound is
   $g\ge g(c)-|g_y(c)|R_y-|g_t(c)|R_t-\frac12(\|g_{yy}\|R_y^2+2\|g_{yt}\|R_yR_t+\|g_{tt}\|R_t^2)$, where the Hessian enclosures are arb evaluations over the whole box.
   The second derivatives use $(\alpha\Phi(z))_{ij}=\alpha(zG z_iz_j-Gz_{ij})$ with explicit $z_{ij}$ (§4.4).
   Choice of lines:
   - $\ell_A,\ell_B$, for a range inside $[1,\infty)$: the PL segment line at the range midpoint, which by concavity lies above $V_W$ globally, or $c_Wt$ if the midpoint is beyond $x_v$.
     For a range reaching below $1$: the candidate with the smallest value at the midpoint, among the first PL segment line and the chords of the bridge cells adjacent to the range on either side but disjoint from it. These chords are valid by P5 and concavity.
   - $\ell_L$: the chord between graph points of $V_W$ to the left and right of the $m$-range.
   - If that fails, **min of lines**: $W(m)\ge\min_j\ell_j(\Phi(m))$ over the lines of all cells (bridge chords, PL segments, $c_Wt$) meeting the $m$-range. The test then requires the Taylor bound $\ge0$ for every such $\ell_j$.
     This is exact on the PL part. It was essential when the $m$-range straddles a node: the chord between neighbours loses an amount that does not shrink with the box.

On $[0,1]$, $W_{up}$ is the minimum of the two neighbouring bridge-cell chord extensions. Next to $x=1$ the first PL segment is used. If the point lies in an uncertain node ball, the bound falls back to monotonicity. $W_{low}$ is the cell chord.
All of these are valid by concavity, with P5 needed for the upper bounds.

### 4.4 Derivative formulas (checked)
With $u=1+\varepsilon\tau^2$ and $w=1-\tau^2$:
- $m_y=u^{-1/2}$, $m_t=-y\varepsilon\tau u^{-3/2}$, $m_{yt}=-\varepsilon\tau u^{-3/2}$, $m_{tt}=-y\varepsilon(u^{-3/2}-3\varepsilon\tau^2u^{-5/2})$;
- $a_y=b_y=w^{-1/2}$, $a_t=(y\tau-1)w^{-3/2}$, $b_t=(1+y\tau)w^{-3/2}$, $a_{yt}=b_{yt}=\tau w^{-3/2}$;
- $a_{tt}=(y-3\tau+2y\tau^2)w^{-5/2}$, $b_{tt}=(y+3\tau+2y\tau^2)w^{-5/2}$.

Checks:
- `upper_selftest3.py`: the verifier's Hessian enclosures agree with high-precision second derivatives entrywise (max difference $0.0$ in double precision, 150 random points).
- `upper_selftest2.py`: the first-order terms agree.

### 4.5 Result of the computation
`upper_verify.py rf2f.npz 21 14 192` (8 processes, 24 s) certified all 192 strips:
- 329,369 boxes in total, of which 1,090 passed the monotone test and 164,900 the Taylor test;
- 0 failures;
- output: `VERIFIED ... c <= 1.286114748407`.

Hence Theorem 2. The sequence of verified bounds was:

| certificate | $c_W$ | $p$ | verified upper bound |
|---|---|---|---|
| `lr_u3200.npz` | 1.286111416612 | 12 / 14 / 16 | 1.287274676 / 1.286402152 / 1.286184095 |
| `rf1.npz` | 1.286112459973 | 18 / 19 | 1.286130629 / 1.286121545 |
| `rf2.npz` | 1.286112477243 | 19 / 20 / 21 | 1.286121562 / 1.286117020 / 1.286114748 |
| `rf2f.npz` (final, replayable) | 1.286112477243 | 21 | **1.286114748** |

`rf2f.npz` has the same nodes as `rf2.npz`, values larger by at most $1.1\cdot10^{-11}$, and the same $c_W$.

At $p=22$, five strips fail: near $(1.0011,\tau\approx0.001)$, and at the structure points 1.0416, 1.1076, 1.1307 and 1.1544 (§5.3) at their extremal $\tau$.
These failures are genuine: the piecewise-linear W is not accurate enough there at this dilation.
Since $U(\sqrt3)$ is proportional to $c_W$, the upper bound grows slightly with $c_W$ at fixed $p$. For example, at $p=19$ `rf1` gives 1.286121545 and `rf2` gives 1.286121562.

### 4.6 Validation of the verifier (evidence, not proof)
- **Negative control** (`negclaim.py`, `negtest_full.py`; log `negclaim_rf2f.log`).
  - At $p=34$, $U$ is provably not a supersolution. At the cell midpoint $x=1.407592773\in J_1$, the single splitting $(1,Y_1(x))$ gives
    $\mathbb B(x)\ge\frac14+\frac{c_W}2\Phi(Y_1(x))$, which exceeds the arb upper bound for $U(x)=W(\lambda x)$ by $2.26\cdot10^{-10}$. A supersolution cannot lie below $\mathbb B$.
  - On this false instance the verifier, capped at $3\cdot10^4$ boxes per strip, reports failed boxes in 191 of the 192 strips.
  - At $p=30$ the same midpoint test is inconclusive (gap $-3.6\cdot10^{-10}$); the verifier fails there too (`negtest_rf2f.log`: three test strips, 14155, 21 and 27 failed boxes). The same three strips pass at $p=21$.
- `upper_selftest.py rf2f.npz 21 14`:
  - Taylor bound $\le$ sampled minimum on 3000 random boxes, and the chosen lines are valid at all samples.
  - Dense sampling of $D$ on $R_1$ (1199 values of $y$, 6000 values of $\tau$) gives minimum $D=5.1\cdot10^{-13}>0$ at $(1.00122,0.00120)$.
  - $\min h/\tau^2$ on $R_0$ is $9.4\cdot10^{-8}>0$.
  - Four float-noise range alarms were re-checked at 200 bits: no violation.
- `upper_selftest4.py rf2f.npz 21 14`: min-of-lines $\le W$ in 2243 tests, and Taylor bound with each line $\le$ sampled minimum in 2832 tests. No failures.
- A diagnostic run (`diag_point.py`) explains the earlier failure that led to the min-of-lines test. That failure was a straddled node at $m\approx1.1544375$, with true slack $\approx1.5\cdot10^{-9}>0$.

## 5. Q2: $\mathbb B$ on $(1,\sqrt3)$

### 5.1 Uniform two-sided approximation
**Theorem 5** [proved, computer-assisted; conditional on P5]. Let $W$ be the function of §4.1 built from `rf2f.npz`, and $\lambda=1-2^{-21}$. Then for all $x\in\mathbb R$:
$$W(x)\le\mathbb B(x)\le W(\lambda x),\qquad 0\le\mathbb B(x)-W(x)\le\frac{2^{-21}c_W e^{-1/2}}{\lambda}<3.72\cdot10^{-7}.$$

*Proof.* The left inequality is Lemma 4.1(a). The right one is P1 applied to $U$ (§4.5). For the error bound, take $x>0$ (for $x\le0$ both sides equal 1).
$V_W$ is concave and equals $c_Wt$ near $t=0$, so its one-sided $t$-derivatives satisfy $0\le V_W'\le c_W$. $W$ is Lipschitz with
$|W'(z)|=V_W'(\Phi(z))\,e^{-z^2/2}\le c_We^{-z^2/2}$ almost everywhere. Therefore
$W(\lambda x)-W(x)\le(1-\lambda)x\,c_We^{-\lambda^2x^2/2}\le(1-\lambda)c_We^{-1/2}/\lambda$, since $\max_x xe^{-\lambda^2x^2/2}=e^{-1/2}/\lambda$. $\square$

Rigorous enclosures (`sandwich_rf2f_p21.log`):

| $x$ | $\mathbb B(x)\in$ | $\mathbb B(x)/\Phi(x)\in$ |
|---|---|---|
| 1.00 | [0.5000000000, 0.5000001716] (true value 1/2) | [1.25726149, 1.25726192] |
| 1.10 | [0.4292885150, 0.4292888665] | [1.26237423, 1.26237526] |
| 1.20 | [0.3658957029, 0.3658960455] | [1.26854684, 1.26854802] |
| 1.30 | [0.3095623245, 0.3095626522] | [1.27579423, 1.27579558] |
| 1.40 | [0.2600733223, 0.2600736306] | [1.28477633, 1.28477785] |
| 1.50 | [0.2153063105, 0.2153066086] | [1.28571155, 1.28571333] |
| 1.60 | [0.1766489705, 0.1766492429] | [1.28601558, 1.28601757] |
| 1.70 | [0.1436703849, 0.1436706307] | [1.28611233, 1.28611453] |
| 1.73 | [0.1348038873, 0.1348041249] | [1.28611248, 1.28611474] |

The ratio rises by 0.0275 on $[1,1.4]$, by 0.0012 on $[1.4,1.6]$, and by less than $10^{-4}$ on $[1.6,\sqrt3]$. It is strictly increasing (Corollary 2.3).

### 5.2 Proved qualitative facts
- $V_{\mathbb B}$ is affine on no interval of $t\in(\Phi(\sqrt3),\Phi(0))$ (Proposition 2.2). This rules out any extremal regime where only infinitesimal ("local") splittings are active.
  If all small-$\tau$ splittings were tight on an interval, then $V$ would be affine there, which is impossible.
- $\mathbb B<c\Phi$ on $(-\infty,\sqrt3)$, and the ratio is strictly increasing (Corollary 2.3).
- For $1<x\le\sqrt2$, let $Y_1(x)=\frac{(1+x^2)-2x\sqrt{2-x^2}}{x^2-1}$, the smaller root of $M[1,Y]=x$. If $Y_1(x)\ge\sqrt3$, the splitting $(1,Y_1(x))$ gives
  $\mathbb B(x)\ge\frac14+\frac c2\Phi(Y_1(x))$ [proved: Bellman inequality, P3, P4].

### 5.3 Numerical structure [numerical]
Source: `structure_survey.py rf2f.npz` (log `survey_rf2f.log`). For each of the 3033 interior PL nodes, the best splitting was computed with the interpolant. The candidates were all $\tau$ landing exactly on a node, plus 900 coarse values.
The picture is identical with `rf1.npz`.

Long-jump intervals:

| interval of $x$ | extremal $x_-$ | extremal $x_+$ | $\tau$ |
|---|---|---|---|
| $J_1=[1.40534,1.40764]$ | $1$ | $[2.5954,2.6471]$ (Gaussian zone) | $0.624$–$0.636$ |
| $J_2=[1.50658,1.50764]$ | $\approx1.40762$ (right end of $J_1$) | $[1.62296,1.62548]\subset J_3$ | $0.107$–$0.108$ |
| $J_3=[1.61940,1.63358]$ | $\approx1.40749$ | $[1.94719,2.00003]$ (Gaussian zone) | $0.261$–$0.284$ |
| $J_4=[1.66763,1.66880]$ | $\approx1.63355$ (right end of $J_3$) | $[1.70376,1.70626]\subset J_5$ | $0.035$–$0.036$ |
| $J_5=[1.70056,1.70950]$ | $\approx1.63338$ | $[1.77643,1.79704]$ (Gaussian zone) | $0.071$–$0.082$ |
| $J_6=[1.72494,1.72734]$ | $\approx1.70946$ (right end of $J_5$) | $[1.74084,1.74580]$ (Gaussian zone) | $0.016$–$0.018$ |

- On $J_1$ this means $\mathbb B(x)=\frac14+\frac c2\Phi(Y_1(x))$, an explicit, smooth, strongly concave piece. $V$'s slope rises from $1.2314$ to $1.2840$ across $J_1$.
- Between consecutive structure intervals there is a cascade of M-means, a generalized dyadic suspension bridge as on $[0,1]$. On $[1,q_1]$, with $q_1\approx1.4053$ the left end of $J_1$:
  - $M[1,q_1]\approx1.17879$–$1.17884$, landing in $J_1$ near its left end;
  - next level: $M[1,1.1788]\approx1.08507$ and $M[1.1788,q_1]\approx1.28388$;
  - next level: $1.04160,\ 1.13070,\ 1.22967,\ 1.34215$;
  - then $1.0206,1.0631,1.1076,1.1544,\dots$.

  Each point's extremal splitting lands on its two parents. The kink sizes of $V_W$ decrease by roughly a factor 10 per level: $2.7\cdot10^{-3}$, $2.5\cdot10^{-4}$/$4.4\cdot10^{-4}$, $3$–$6\cdot10^{-5}$, $3$–$5\cdot10^{-6}$.
  The cascade $[r_1,J_2]$ has 1.45544, 1.4311, 1.4806; the cascade $[J_2,J_3]$ has 1.56125, 1.5338, 1.5897.
- The kink at $x=1$: the $t$-slope is 0.5933 on the bridge side and 1.2270 on the $x>1$ side.
- The nodes not in this list (about 1400) have best splittings with $\tau<0.01$ onto neighbouring nodes. This is the grid-level trace of finer cascade levels.

**Conjectural description (S).** $(1,\sqrt3)$ is the closure of a countable union of the following pieces:
- (i) primary intervals $J_1,J_3,J_5,J_6,\dots$ (accumulating at $\sqrt3$). On each, the extremal splitting has $x_+$ in the Gaussian zone $[\sqrt3,\infty)$ and $x_-$ almost constant on the interval: $x_-=1$ on $J_1$, and otherwise a point inside the previous primary interval, just left of its right end. So $\mathbb B=\frac12[\mathbb B(x_-)+c\Phi(x_+)]$ there, in closed form given $c$ and $\mathbb B(x_-)$.
- (ii) secondary intervals ($J_2,J_4,\dots$) jumping from a point near the right end of a primary interval into the next primary interval.
- (iii) suspension-bridge cascades of M-means filling the gaps. At their dyadic points $\mathbb B$ is the average of its two parents.

$V$ would then be strictly concave on the jump intervals and singular, with dense kinks, on the cascades. This refines the openness block's "local moves plus long jumps": in this picture the local regime is replaced by bridge cascades (Proposition 2.2).

## 6. Reproduction (all files in `targets/cww-constant/code_A/`)
Software: Python 3.12.3, numpy 2.5.5, scipy 1.18.1, mpmath 1.3.0, python-flint 0.9.0 (arb balls). 8 cores. Commands are run in `code_A/`.

| step | command | time | output |
|---|---|---|---|
| float solve (choices only) | `python3 solver2.py grid_u3200.npy 12 300 s2_u3200.npz` | ~35 min | `s2_u3200.npz` |
| first certificate | `python3 lower_rigorous.py s2_u3200.npz 12 8 600 lr_u3200.npz` | ~2 min | $c\ge1.286111416612$ |
| refinement (choices) | `python3 refine.py lr_u3200.npz rf1.npz 12 8 3 400`; `python3 refine.py rf1.npz rf2.npz 12 12 2 600` | ~5 + 5 min | $c\ge1.286112477243$ |
| final certificate with stored moves | `python3 finalize.py rf2.npz 12 12 rf2f.npz` | ~1 min | `rf2f.npz` |
| **T1 check** | `python3 check_lower.py rf2f.npz` | ~1 min | `stored w dominated by replay: True`, `c >= 1.286112477243329` |
| **T2 check** | `python3 upper_verify.py rf2f.npz 21 14 192` | 24 s | `VERIFIED ... c <= 1.286114748407` |
| self-tests | `python3 upper_selftest.py rf2f.npz 21 14`; `python3 upper_selftest2.py`; `python3 upper_selftest3.py`; `python3 upper_selftest4.py rf2f.npz 21 14` | < 1 min | §4.6 |
| negative control | `python3 negclaim.py rf2f.npz 34`; `python3 negtest_full.py rf2f.npz 34 192 30000` | ~3 min | §4.6 |
| Q2 tables | `python3 structure.py rf2f.npz 21`; `python3 structure_survey.py rf2f.npz 0.01` | < 1 min | §5 |

Only the two checks in bold carry the proofs. Every other step only produces the inputs (grid, moves), and any input gives a valid certificate.
An auditor can start from `rf2f.npz` (or regenerate it). The check for T2 depends on `rf2f.npz` only through $(\xi_k,w_k)$, and their validity is what `check_lower.py` establishes.
Logs: `lr_u3200.log`, `rf1.log`, `rf2.log`, `uv_*.log`, `selftest1_rf2f_p21.log`, `selftest2.log`, `selftest3.log`, `selftest4_rf2f_p21.log`, `negtest_rf2f.log`, `negclaim_rf2f.log`, `survey_rf2f.log`, `sandwich_rf2f_p21.log`.
The two final checks are logged in `uv_rf2f_p21.log` and, for the replay, in the `check_lower.py` output quoted above.

MD5 checksums of the files used here:

| file | md5 |
|---|---|
| `rf2f.npz` | `d6f7827b034731367122892a8431c7b4` |
| `rf1.npz` | `ae18381a3d29d5758ffdf3d274b5bf29` |
| `lr_u3200.npz` | `8352d70665be732ab5d75914cf5aa33f` |
| `grid_u3200.npy` | `f2d2be2ceaa8a91b0ccf207cef7000a6` |
| `lower_rigorous.py` | `5fd3ea0e1392cd94da8e2900f91743c4` |
| `check_lower.py` | `a6283a323bca1440812f804141a24752` |
| `upper_verify.py` | `b940ba10e83caf8888a4c4171d108ffa` |

A regenerated `rf2f.npz` may differ in the last bits if the non-rigorous float choices differ across platforms. Any regenerated file is again a valid certificate.

## 7. Audit guide (where an error would have to be)
1. **P5 dependence.** T2 and T5 use upper bounds for $\mathbb B$ on $[0,1]$ (bridge-cell chord extensions in `Wup` and `upper_line`). These need $\mathbb B(\mathcal A(k/2^{14}))\le1-k/2^{14}$, which is the paper's computer-assisted theorem.
   An elementary substitute would use the extension of the first PL segment, with $t$-slope 1.227 instead of the bridge-side 0.593. It would overestimate $\mathbb B$ just left of $x=1$ by an amount of order $10^{-3}$ (an estimate, not tested). That is far above the margins, about $10^{-9}$, so T2 would be expected to fail. T1 does not use P5.
2. **Floating point.** The argument assumes IEEE binary64 round-to-nearest for each numpy operation followed by `nextafter`, and correct arb enclosures. `lo`/`hi` add an extra ulp outward.
3. **`lower_rigorous.Certificate`.** Check `landing` (bracketing via `searchsorted(..., 'right')-1`, chord weights, and the beyond-last-node case), `sweep`, `monotone`, `hull` (index bookkeeping of hull vertices), and `cbound`. Check that `check_lower.py` replays from the initial state.
4. **`upper_verify.py`.**
   - `prepare_W`: certified strict slope increase and the junction at $x_v$.
   - `ranges`: the $a_{lo}$ branch uses $\sqrt{y_0^2-1}$ whenever $\tau=1/y$ may lie in $[t_0,t_1]$. The tolerance $10^{-9}$ only widens this branch, which is always valid.
   - `Wlow`/`Wup`/`upper_line`/`lower_line`/`lower_lines`: the validity conditions of §4.3.
   - `taylor`/`hessian`: the Lagrange remainder is enclosed over the whole box.
   - `lemma_tau0`: the Lemma 4.5 bound.
   - `verify_strip`: the $\tau$-edges cover $[\tau_0,1]$, and the strips cover $[1,x^*]$.
   - `cbound`: uses $\mathrm{lo}(\lambda\sqrt3)\ge x_v$.
5. **Logic.**
   - Lemma 1.1 (needed because Lemma 4.2 only treats $a,b\ge0$).
   - The junction argument in Lemma 4.1(b).
   - That P1 needs no continuity of $U$; ours is continuous anyway.

## 8. What remains open (smallest missing pieces)
- **Exact value of $c$.** This is not obtained. A route: prove the structure (S) and turn it into a shooting equation for $c$. That would mean proving that on some interval the extremal splitting is $(1,Y_1(x))$. Concretely:
  - *Missing lemma A:* there is an interval $J\ni1.4065$ with $\mathbb B(x)=\frac14+\frac c2\Phi(Y_1(x))$ on $J$. Only "$\ge$" is proved.
  - *Missing lemma B:* the gaps between structure intervals carry exact M-bridges, as on $[0,1]$ (§2.7 of the paper).

  With A and B, one would build a candidate supersolution from the structure and fix $c$ by its continuity at $\sqrt3$. Verifying such a candidate would need the paper's §2.7 machinery on each bridge.
- **Tighter enclosure.** The gap $c_+-c_-$ is almost exactly the dilation cost, about $3.70\,c\,2^{-p}$. To verify $p\ge22$ one needs nodes at rigorous enclosures of the cascade points (1.0416, 1.1076, 1.1307, 1.1544, ...), so that $W$ has the true kinks. A rough estimate: each $+1$ in $p$ needs about $\sqrt2$ finer structure near the tight points. Floating-point node values limit this at about $p\approx26$.
- **Independence from P5.** An elementary upper bound for $\mathbb B$ on $[0,1]$ accurate to about $10^{-8}$ near $x=1$ would remove the condition.
- **Audit status.** Nothing has been audited yet. In particular, T1, T2 and T5 need the independent replay of §6 and the code review of §7.

## 9. Ledger (mirrors `NOTE.md` §7)
- C1: [proved] (Proposition 2.2, with Corollary 2.3).
- C2: [proved, computer-assisted] $c\ge1.286112477243$ (Theorem 1). The target "within $10^{-4}$ of the numerical value" is met.
- C3: [proved, computer-assisted; conditional on P5] $c\le1.286114748407$ (Theorem 2). The target "within $10^{-3}$" is exceeded: the enclosure width is $2.3\cdot10^{-6}$.
- C4: [proved, computer-assisted; conditional on P5] uniform approximation (Theorem 5); qualitative facts [proved] (§5.2); structure (S) [numerical] (§5.3).
- C5: [proved] (Proposition 2.4).
- Exact closed form for $c$: [failed / open] (§8).

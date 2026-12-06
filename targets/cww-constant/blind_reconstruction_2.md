# Blind reconstruction, level 2: target `cww-constant`, claim (2) $c\le 1.286114748407$ (conditional on P5)

Role: blind reconstructor, level 2. Date: 2026-12-06. No git write command was run.

**What I opened.** I opened `targets/ROLES.md`, `targets/cww-constant/NOTE.md` and `data/src/P135/ChWW.tex`. From
`targets/cww-constant/code_A/rf2f.npz` I read only the arrays `xi` and `w`.
During Phase 1 I did **not** open the following: `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`, any `.py` or
`.log` file in `code_A/`, anything in `blind_code/`, anything in `paper/cww-constant/`, and `AUDIT.md`. The only information
about the constructor's method that I had was the task statement (hints H1 to H6) and the one-line ledger entry in NOTE.md §7,
which gives the command name `upper_verify.py rf2f.npz 21 14 192`.
All code in `targets/cww-constant/blind2_code/` is my own and was written from scratch.

---------------------------------------------------------------------------------------------------------------------------

## PHASE 1 (independent proof and computation)

### 1.0 Result

**Theorem.** This result is computer-assisted. It is conditional on P5 (the identity $\mathbb B=1-\mathcal A^{-1}$ on $[0,1]$,
computer-assisted in the paper) and on the data property $w_k\le\mathbb B(\xi_k)$, which was given as verified. Let $W$ be the
function built from the data in §1.2, and let $\lambda=1-2^{-21}$. Then $U(x)=W(\lambda x)$ is a supersolution. Hence
$$
c=\frac{\mathbb B(\sqrt3)}{\Phi(\sqrt3)}\le \frac{c_W\,\Phi(\lambda\sqrt3)}{\Phi(\sqrt3)}
=1.286114748406588031065\ldots\ (\pm4\cdot10^{-22})\;<\;1.286114748407 .
$$

Further findings:
* **p = 21 is sharp for this $W$.** For $p=22,23,24,30$ the function $U=W((1-2^{-p})\,\cdot)$ is provably **not** a
  supersolution: my verifier finds explicit points with certified $D<0$. A second, independent mpmath evaluation confirms
  them (§1.8).
* **Negative control.** At $p=30$ the verifier fails, as required: 631 failed initial boxes, and 239 of them have a certified
  negative point. The most negative value found is $D\le-5.636\cdot10^{-11}$.
* $W$ itself (that is, $\lambda=1$) is not a supersolution: $D=-1.119\cdot10^{-10}$ at $(a,b)=(1.13070248\ldots,1.17878743\ldots)$.

### 1.1 Notation and the facts used

$\Phi(x)=\int_x^\infty e^{-s^2/2}ds$, $\varphi(x)=e^{-x^2/2}$ (so $\Phi'=-\varphi$), $\Psi=\Phi^{-1}$, $t=\Phi(x)$.
$M[a,b]=\frac{a+b}{\sqrt{4+(b-a)^2}}$, $X(x,\tau)=\frac{x+\tau}{\sqrt{1-\tau^2}}$. For $0<\lambda<1$ put
$\varepsilon=\lambda^{-2}-1$ and
$$
M_\lambda[a,b]=\frac{a+b}{\sqrt{4+(b-a)^2/\lambda^2}}=\lambda M[a/\lambda,b/\lambda],\qquad
D(a,b)=W(M_\lambda[a,b])-\tfrac12\big(W(a)+W(b)\big).
$$
For $a<b$ write $y=M[a,b]$, $\tau=\frac{b-a}{\sqrt{4+(b-a)^2}}\in(0,1)$ and $m=M_\lambda[a,b]$. Then $a=X(y,-\tau)$, $b=X(y,\tau)$ and
$$m=y/\sqrt{1+\varepsilon\tau^2}\in[\lambda y,\,y]\quad(a+b\ge0).$$
(Indeed $4+d^2=4/(1-\tau^2)$ and $4+d^2/\lambda^2=4(1+\varepsilon\tau^2)/(1-\tau^2)$ for $d=b-a$.)

Facts from the paper (TeX sections), as summarized in NOTE.md §3 and re-read in `ChWW.tex`:
* **(F1)** [§2.3, TeX l.385–431] A supersolution is a non-negative, non-increasing, continuous $B$ with $B=1$ on $(-\infty,0]$
  satisfying the Bellman inequality. $\mathbb B$ is the least supersolution. In triple form the Bellman inequality reads
  $B(M[x_-,x_+])\ge\frac12(B(x_-)+B(x_+))$, and it suffices to check triples with $x_-,x,x_+\ge0$.
* **(F2)** [§2.2, §2.4] $\mathbb B$ is continuous and non-increasing, and $\mathbb B=1$ on $(-\infty,0]$. Also
  $g:=\mathbb B\circ\Psi$ is concave and $\mathbb B/\Phi$ is non-decreasing.
* **(F3)** [§2.6] $\Phi$ satisfies the Bellman inequality at every $x\ge\sqrt3$, for all $\tau$.
* **(F4)** [§2.7, TeX l.588–591] $\mathbb B(1)=\frac12$ (elementary). [§2.1, TeX l.232–256] $\mathcal A$ is continuous and strictly
  increasing, and $\mathcal A(t)\le2t$.
* **(F5) = P5** [§2.7, computer-assisted in the paper] $\mathbb B=1-\mathcal A^{-1}$ on $[0,1]$. In particular
  $\mathbb B(\mathcal A(j2^{-n}))=1-j2^{-n}$ exactly, and $\mathbb B(x)\le1-x/2$ on $[0,1]$ (combine with $\mathcal A(t)\le2t$).
* **(F6)** [given as verified] $w_k\le\mathbb B(\xi_k)$ for every node, and $w$ is non-increasing.

### 1.2 Construction of $W$ (code: `wmodel.py`)

* **Nodes.** I take the data nodes with indices 2048 to 6119: $\xi_{2048}=0.9999999999999999$ up to
  $\xi_{6119}=x_v=1.7310625$, 4072 nodes in all. The first node is replaced by the exact pair $(1,\frac12)$, which is allowed by
  (F4).
* **Hull.** In the coordinate $t=\Phi(x)$, I take the upper concave hull of the points $(\Phi(\xi_k),w_k)$. It is computed in
  arb (128 bits): a node is kept only if the strict decrease of slopes there is *certified*, and otherwise it is deleted.
  3035 nodes are kept: $1=X_0<\dots<X_N=x_v$ with $N=3034$, values $V_k$, and $T_k=\Phi(X_k)$ (arb balls).
* **Definition of $h=W\circ\Psi$ on $(0,\Phi(0)]$.**
  - On $[T_N,T_0]$, $h$ is the piecewise-linear (PL) interpolation of the points $(T_k,V_k)$. Cell $k$ is $[X_{k-1},X_k]$
    with line $L_k(t)=\alpha_k+\beta_kt$.
  - On $(0,T_N]$, $h(t)=c_Wt$ with $c_W=V_N/T_N$. This is line $L_{N+1}$.
  - On $[\Phi(1),\Phi(0)]$, $h=g=\mathbb B\circ\Psi$ (the "bridge").
  - $W=h\circ\Phi$ on $[0,\infty)$ and $W=1$ on $(-\infty,0]$.
* **Certified numbers** (output of `python3 wmodel.py`):
```
W: PL nodes total 4072, kept 3035 (N=3034 cells), x_v=1.7310625
W: c_W = [1.2861124772433293568 +/- 3.96e-20]
W: concavity certified: True  min slope gap (lower bound) = 1.821e-13
W: slope gap at x_v: c_W - beta_N = [3.4670e-11 +/- 1.51e-16]
W: beta_1 = [1.227034215 +/- 1.80e-10]  beta_N = [1.28611247720866 +/- 7.95e-16]
bridge level-12 nodes vs data: max |diff| = 1.110e-16
```
  Here $0<\beta_1<\beta_2<\dots<\beta_N<c_W$ is certified. The bridge points $\mathcal A(j2^{-n})$ are recomputed in arb from the
  paper's recursion $\mathcal A(t)=M[\mathcal A(t^-),\mathcal A(t^+)]$. At level 12 they agree with `xi[0:2049]` to $1.1\cdot10^{-16}$,
  and the data values there equal $1-k/4096$ exactly.

**Lemma 1 (properties of $W$).**
(a) $h$ is concave and non-decreasing on $(0,\Phi(0)]$.
(b) $W\le\mathbb B$ on $\mathbb R$.
(c) $W\le c_W\Phi$ on $[0,\infty)$, and every slope of $h$ on $(0,\Phi(1)]$ is at most $c_W$.
(d) $W$ is continuous and non-increasing, takes values in $[0,1]$, and equals $1$ on $(-\infty,0]$.
(e) Every line $L_k$ ($1\le k\le N+1$) majorizes $h$ on $(0,\Phi(0)]$. Hence, for $x\ge1$ in an interval $J$,
    $W(x)=\min\{L_k(\Phi(x)):\ \text{cell }k\text{ meets }J\}$, where the tail line is included if $J$ reaches $x_v$.
    For a bridge cell $C_{j,n}=[\mathcal A(j2^{-n}),\mathcal A((j+1)2^{-n})]$, consider the chord in $(t,h)$ through its two
    endpoints, whose values are $1-j2^{-n}$ and $1-(j+1)2^{-n}$ by (F5). It is a minorant of $h$ on $\Phi(C_{j,n})$ and a
    majorant outside.

*Proof.*
(a) Inside the PL part, concavity is the certified slope chain, and at $T_N$ we have $\beta_N<c_W$. On the bridge,
$h=g$ is concave by (F2).
At $\Phi(1)$: $\beta_1=(\frac12-V_1)/(\Phi(1)-T_1)$ with $V_1\le g(T_1)$ (F6) and $g(\Phi(1))=\frac12$ (F4). So $\beta_1$ is at
least the slope of the chord of $g$ over $[T_1,\Phi(1)]$, which is at least $g'_+(\Phi(1))$. That in turn is at least every chord
slope of $g$ to the right of $\Phi(1)$. Hence the slopes are non-increasing across $\Phi(1)$.
Monotonicity: all $\beta_k>0$, and $g$ is non-decreasing because $\mathbb B$ is non-increasing and $\Psi$ is decreasing.
(b) On $(-\infty,1]$ we have equality. On $[1,x_v]$, $h$ interpolates points lying below the concave $g$, so $h\le g$. On
$[x_v,\infty)$: $c_W\Phi(x)=V_N\Phi(x)/\Phi(x_v)\le\mathbb B(x_v)\Phi(x)/\Phi(x_v)\le\mathbb B(x)$, since $\mathbb B/\Phi$ is
non-decreasing.
(c) $h$ is concave with $h(t)=c_Wt$ near $0$, so $h(t)\le c_Wt$ and all slopes are at most $c_W$.
(d) Continuity holds at $1$ (both sides equal $\frac12$) and at $x_v$ (both sides equal $V_N$). The rest follows from (a), (b) and
(F2).
(e) This is concavity, using the exact bridge values (F5). $\square$

### 1.3 Reduction to $D\ge0$, and the final bound

By Lemma 1(d), $U=W(\lambda\,\cdot)$ is non-negative, non-increasing and continuous, and $U=1$ on $(-\infty,0]$. By (F1) it
remains to check $U(M[a',b'])\ge\frac12(U(a')+U(b'))$ for $0\le a'<b'$.
With $a=\lambda a'$ and $b=\lambda b'$ we have $\lambda M[a/\lambda,b/\lambda]=M_\lambda[a,b]$. So:

**$U$ is a supersolution $\iff D(a,b)\ge0$ for all $0\le a<b$.**

In that case $\mathbb B\le U$ by (F1). Since $\lambda\sqrt3\ge x_v$, we get
$\mathbb B(\sqrt3)\le W(\lambda\sqrt3)=c_W\Phi(\lambda\sqrt3)$. Output of `python3 final_bound.py 21 22`, at 200 bits:
```
p=21: lam*sqrt3 - x_v = [0.00098748166 +/- 2.70e-12] (>0: True)
      c_W = [1.286112477243329356760 +/- 4.06e-22]
      c_W Phi(lam sqrt3)/Phi(sqrt3) = [1.286114748406588031065 +/- 3.62e-22]
      <= 1.286114748407 certified: True   (slack [4.1197e-13 +/- 1.07e-18])
```
For p = 22 the same formula would give $1.2861136128\ldots$, but p = 22 fails (§1.8).

### 1.4 Regions where $D\ge0$ by hand (Lemma 3)

Let $0\le a<b$. Then $D(a,b)\ge0$ in each of the following cases.

* **(i) $m\le1$**, in particular $y\le1$, i.e. $ab\le1$. Here $W(m)=\mathbb B(m)\ge\mathbb B(y)$, because $m\le y$ and $\mathbb B$ is
  non-increasing. Also $W(a)\le\mathbb B(a)$ and $W(b)\le\mathbb B(b)$. Since $\mathbb B$ is a supersolution,
  $\mathbb B(y)\ge\frac12(\mathbb B(a)+\mathbb B(b))$.
* **(ii) $y\ge\sqrt3$.** We have $m\ge\lambda y\ge\lambda\sqrt3\ge x_v$, so $W(m)=c_W\Phi(m)\ge c_W\Phi(y)$. Then (F3) and
  Lemma 1(c) give $c_W\Phi(y)\ge\frac{c_W}2(\Phi(a)+\Phi(b))\ge\frac12(W(a)+W(b))$.
  This case needs $\lambda\sqrt3\ge x_v$, i.e. $p\ge11$.
* **(iii) $a\ge m$.** Then $W(b)\le W(a)\le W(m)$.
* **(iv) $a\ge\sqrt3$.** If $y\ge\sqrt3$, case (ii) applies. Note that $y<\sqrt3\iff b^2-4ab+a^2+6>0$. For $b\ge a\ge\sqrt3$
  this forces $b>2a+\sqrt{3a^2-6}$, because the smaller root $2a-\sqrt{3a^2-6}$ is at most $a$. Then
  $b-a>a+\sqrt{3a^2-6}\ge 4a/(a^2-1)$: the two sides are equal at $a=\sqrt3$, the left side increases and the right side decreases.
  This is equivalent to $y\le a$, since $y\le a\iff 4a\le(b-a)(a^2-1)$. Hence $m\le y\le a$ and case (iii) applies.
* **(v) $0<a\le1$, $b\ge10$.** If $ab\le1$, case (i) applies; otherwise $y>1$ and $a>1/b$.
  - By Lemma 1(c), $W(m)\ge W(y)\ge\frac12-c_W(\Phi(1)-\Phi(y))\ge\frac12-c_W\varphi(1)(y-1)$.
  - Next, $y-1=\frac{4ab-4}{\sqrt{4+d^2}\,(a+b+\sqrt{4+d^2})}\le\frac{2ab}{d^2}\le\frac{2ab}{(b-1)^2}$, where $d=b-a$.
  - By (F5), $W(a)=\mathbb B(a)\le1-a/2$. Also $W(b)\le c_W\Phi(b)\le c_We^{-b^2/2}/b$.
  - With $K=c_We^{-1/2}\le0.7801$ and $b/(b-1)^2\le10/81$ (decreasing in $b$), these give
    $D\ge a\big(\tfrac14-\tfrac{2Kb}{(b-1)^2}\big)-\tfrac{c_W}{2}\tfrac{e^{-b^2/2}}b\ge\tfrac{0.0573}{b}-\tfrac{0.65\,e^{-50}}{b}>0.$
  - Consequence: every $0<a\le0.1$ is covered, because $ab>1$ forces $b>10$.
* **(vi) $1\le a\le\sqrt3$, $b\ge3$: $D(a,b)\ge D(a,3)$.** Here $a(b-a)\ge a(3-a)\ge2\ge2\lambda^2$, so
  $\partial_bM_\lambda=(4-2a(b-a)/\lambda^2)\,q^{-3/2}\le0$. As $b$ grows, $m$ decreases, so $W(m)$ increases, while $W(b)$
  decreases. Hence $D$ is non-decreasing in $b$ on $[3,\infty)$.
* **(vii) small $\tau$:** $y\in[1,\sqrt3]$ and $\tau\le\tau_0(y)$ (Lemma S below, with certified $\tau_0$ per $y$-strip).
  Let $F:=\Phi(m)-\frac12(\Phi(a)+\Phi(b))$. If $F\ge0$, then Jensen and monotonicity (Lemma 1(a)) give
  $D=h(\Phi(m))-\frac12[h(\Phi(a))+h(\Phi(b))]\ge h(\Phi(m))-h(\frac12[\Phi(a)+\Phi(b)])\ge0$. Here $a>0$ because $y\ge1>\tau$.
* **(viii) $a<0$** reduces to $a=0$: $\partial_aM_\lambda=(4+2b(b-a)/\lambda^2)q^{-3/2}>0$, so $m$ decreases when $a$ is
  lowered, while $W(a)=1=W(0)$. At $a=0$ we have $m<1$, so case (i) applies.

**Coverage.** Cases (i)–(viii) leave exactly two regions for the computer:
- $\mathcal R_1$: $a\in[0.1,1]$, $b\in[1,10]$. For these $a$, $b\le1$ is case (i) and $b\ge10$ is case (v).
- $\mathcal R_2$: $a\in[1,\sqrt3]$, $b\in[a,3]$. For these $a$, $b\ge3$ reduces to $b=3$ by (vi), and $a\ge\sqrt3$ is case (iv).

The diagonal $a=b$ gives $D=0$. Near it, $D$ is positive only at second order, so boxes touching the diagonal must be absorbed by
case (vii).

### 1.5 Lemma S (small $\tau$; code `smalltau.py`)

**Lemma S.** Let $\varepsilon>0$, $y\in[1,\sqrt3]$ and $0<\tau\le\tau_*<1$, and let $F$ be as in (vii). Then
$$F\ \ge\ \varphi(y)\,\tau^2\Big[\frac{y\varepsilon}{2(1+\varepsilon)}-\frac{K(y,\tau_*)}4\,\tau^2\Big],\qquad
K(y,\tau_*)=(1-\tau_*^2)^{-3/2}\Big[\frac{y\cosh\!\big(\frac{y\tau_*}{1-\tau_*^2}\big)}{1-\tau_*^2}-\frac{y^3}3\Big]\ \ (\ge0).$$

*Proof.* Split $F=F_\varepsilon+F_0$ with $F_\varepsilon=\Phi(m)-\Phi(y)$ and $F_0=\Phi(y)-\frac12(\Phi(a)+\Phi(b))$.

*The term $F_\varepsilon$.* $F_\varepsilon=\int_m^y\varphi\ge(y-m)\varphi(y)$. Put $r=(1+\varepsilon\tau^2)^{-1/2}\le1$. Then
$1-r\ge\frac{1-r^2}2=\frac{\varepsilon\tau^2}{2(1+\varepsilon\tau^2)}\ge\frac{\varepsilon\tau^2}{2(1+\varepsilon)}$, so
$y-m\ge\frac{y\varepsilon\tau^2}{2(1+\varepsilon)}$.

*The term $F_0$.* Let $G(\sigma)=\frac12[\Phi(X(y,-\sigma))+\Phi(X(y,\sigma))]$. Using
$\partial_\sigma X(y,\pm\sigma)=\pm(1\pm y\sigma)(1-\sigma^2)^{-3/2}$ and
$\varphi(X(y,\pm\sigma))=E\,e^{\mp v}$, where $E=e^{-(y^2+\sigma^2)/(2(1-\sigma^2))}$, $v=\frac{y\sigma}{1-\sigma^2}$ and $u=y\sigma$:
$$G'(\sigma)=E\,(1-\sigma^2)^{-3/2}\,[\sinh v-u\cosh v],\qquad F_0=-\int_0^\tau G'.$$
Now write $\sinh v-u\cosh v=(v-u)\cosh v+(\sinh v-v\cosh v)$. Here $v-u=\frac{y\sigma^3}{1-\sigma^2}$ and
$\sinh v-v\cosh v=-\sum_{k\ge1}\frac{2k\,v^{2k+1}}{(2k+1)!}\le-\frac{v^3}3\le-\frac{y^3\sigma^3}3$.
So $\sinh v-u\cosh v\le\sigma^3\big[\frac{y\cosh v}{1-\sigma^2}-\frac{y^3}3\big]$.
The bracket is non-negative for $y\le\sqrt3$ and increasing in $\sigma$. With $E\le\varphi(y)$ this gives
$G'(\sigma)\le\varphi(y)K(y,\tau_*)\sigma^3$ for $\sigma\le\tau_*$, hence $F_0\ge-\varphi(y)K\tau^4/4$. $\square$

*Sanity check.* `python3 lemmaS_check.py` (mpmath, 40 digits) tests 2000 random $(y,\tau_*,\tau,\varepsilon)$ cases; the minimum
of $F-$bound is $9.6\cdot10^{-32}$, never negative. The identity $F_0=-\int_0^\tau G'$ agrees with direct evaluation to 15 digits.

*Use.* I cover $[1,\sqrt3]$ by 367 strips $[y_i,y_{i+1}]$: 366 of width $0.002$, plus $[1.732,\sqrt3]$. For each strip a float
$\tau_0$ is chosen, and the following is certified in arb:
$$\frac{y_i\varepsilon}{2(1+\varepsilon)}-\sup_{y\in\text{strip}}K(y,\tau_0)\,\frac{\tau_0^2}4>0 .$$
By Lemma S this gives $F>0$ for $0<\tau\le\tau_0$, and each strip is certified twice (assert).
For $p=21$, $\varepsilon=9.5367500\cdot10^{-7}$. Output of `python3 smalltau.py 21`, abridged:
```
p=21 eps=[9.5367500e-7 +/- 1.48e-15] strips=367
  y in [1.000,1.002]  tau0=0.00168047  (asymptotic sqrt(2eps/(1-y^2/3))=0.00169315)
  y in [1.400,1.402]  tau0=0.00232905  (asymptotic sqrt(2eps/(1-y^2/3))=0.00235197)
  y in [1.720,1.722]  tau0=0.0110937  (asymptotic sqrt(2eps/(1-y^2/3))=0.0128384)
  last strip y=1.7320 tau0=0.0290133
```
The certified $\tau_0$ is within about 1% of the sharp asymptotic value $\sqrt{2\varepsilon/(1-y^2/3)}$, which
is the limit of the leading Taylor terms of $F$.

### 1.6 The box verifier (code `boxes.py`, driver `verify.py`)

**Region and initial partition.**
* $a$-intervals:
  - 227 bridge cells $C_{j,9}$, those whose right end is at least $0.1$. A bridge cell is used through its exact endpoints
    $\mathcal A(j2^{-9})$, enclosed in arb.
  - 380 groups of 8 consecutive PL cells covering $[1,x_v]$.
  - one tail interval $[x_v,1.7330]$.
* $b$-intervals:
  - the same 380 PL groups;
  - 25 tail pieces covering $[x_v,3]$;
  - for bridge $a$ only, 28 further pieces covering $[3,10]$.
* All pairs: 252,596 initial boxes. They cover $\mathcal R_1\cup\mathcal R_2$.

**Per box $Q=I_a\times I_b$**, depth-first with subdivision:
1. **Enclosures.**
   - $y$ and $m$ ranges: the signs of $\partial_a=(4+2b(b-a)\lambda^{-2})q^{-3/2}$ and $\partial_b=(4-2a(b-a)\lambda^{-2})q^{-3/2}$
     are certified over $Q$, and then the corners give the range. If a sign is not certified, interval extension is used.
   - $\tau$ range: from the range of $b-a$.
   - All are computed in arb and converted to floats with **outward rounding** (`nextafter`).
2. **Skip rules.** Each rule implies $D\ge0$ at every point of $Q$ with $a\le b$:
   - $b_{hi}\le a_{lo}$ (then $a=b$, so $D=0$; points with $b<a$ are mirror images);
   - $y_{hi}\le1$ (case i) or $y_{lo}\ge\sqrt3$ (case ii);
   - $m_{hi}\le1$ (case i);
   - $a_{lo}\ge m_{hi}$ (case iii);
   - $\tau_{hi}\le\min\tau_0$ over the strips meeting the $y$-range (case vii).
3. **Cheap bound.** $D\ge W(m_{hi})-\frac12(W(a_{lo})+W(b_{lo}))$, by monotonicity. All three values are exact. For a bridge cell
   $W(a_{lo})$ is replaced by the exact value $1-j2^{-n}$ at its true left endpoint (F5).
4. **Taylor bound**, used when both widths are below $0.05$.
   - Majorant lines $\ell_a,\ell_b$ of $h$ on $\Phi(I_a),\Phi(I_b)$ (Lemma 1(e)):
     - the exact line, if the interval lies in one PL cell or in the tail;
     - else the line of a cell meeting the interval;
     - for bridge cells, the extended chords of the two neighbouring bridge cells (or $L_1$ for the last bridge cell). The best
       pair is taken.
   - Lines for $W(m)$: all $L_k$ of PL cells meeting the $m$-range, plus the tail line if $m_{hi}\ge x_v$. On the part of $Q$
     where $m\ge1$, $W(m)$ equals their minimum *exactly*; points with $m<1$ are covered by case (i). If more than 8 lines are
     involved, the chord of $h$ over $[\max(m_{lo},1),m_{hi}]$ is used instead, which is a minorant.
   - For each line $L$, put $G_L=L(\Phi(m))-\frac12\ell_a(\Phi(a))-\frac12\ell_b(\Phi(b))$. Then $D\ge\min_LG_L$ on $Q$, and
     each $G_L$ is bounded below by three steps:
     - take its degree-2 Taylor polynomial at the float centre of $Q$, with coefficients computed in arb (128 bits) by bivariate
       Taylor arithmetic of order 3;
     - minimize that polynomial **exactly** over the rectangle: vertices, critical points on edges and interior critical point,
       each with certified sign tests, and a crude bound whenever a sign is undecided;
     - subtract the Lagrange remainder $\sum_{|\alpha|=3}\sup_Q|\partial^\alpha G_L/\alpha!|\,r^\alpha$. The third-order
       coefficients are enclosed by running the same Taylor arithmetic on the balls of $Q$.
5. **Split.** Otherwise split $Q$: PL intervals at PL nodes, so that $W(a)$ and $W(b)$ are each a single line on a leaf; bridge
   cells dyadically; tail intervals by bisection.
6. **Failure handling.** A sub-box is declared failed, and its initial box abandoned (fail-fast), if one of these happens:
   - a certified upper bound of $D$ at its centre is negative;
   - its width drops below $10^{-11}$;
   - a node budget of $2\cdot10^5$ is exceeded.

**Floating point.** Floats appear only in four roles:
- (1) box endpoints and centres, which are exact binary numbers converted exactly to arb;
- (2) outward-rounded enclosures of arb quantities;
- (3) the final sign decisions "lower bound $>0$", taken on round-to-nearest images of exact arb lower bounds. These are
  sign-safe: rounding is monotone, and a correctly rounded difference of distinct floats is never zero;
- (4) heuristics (which side to split, widths), which do not affect soundness.

All transcendental functions ($\mathrm{erfc}$, $\exp$, $\cosh$, $\sqrt{\cdot}$) are arb ball functions.

**Tests of the verifier.** Output of `python3 selftest.py` (`selftest.log`):
```
1. Taylor coefficient max rel err vs mpmath diff: 9.24e-37
2. quadmin: no violations; max gap (bruteforce - lb) = 3.191e-05
3. box bounds: 290 boxes tested, 0 violations; median gap 1.58e-14, max gap 3.32e-11
```
In test 3, random boxes have their certified bounds compared with dense sampling.

`validate_leaves.py` records certified leaves and samples $D$ at $9\times9$ exact points in each. I ran it on four
$a$-slabs: $[1.13,1.131]$, $[1.0848,1.0856]$, $[1.40,1.41]$ and $[1.60,1.62]$, with 300 leaves sampled per slab. There were no
violations; for example, one leaf has sampled minimum $1.747\cdot10^{-12}$ against certified $1.304\cdot10^{-12}$.

`validate_skips.py 21 1 1` replays the full $p=21$ run with recording on. For every one of the 148,701 skipped sub-boxes it
samples one exact point with $a\le b$, recomputes $y$, $m$, $\tau$ in arb, and checks two things: that they lie in the recorded
ranges, and that the recorded skip reason holds at the point. For the small-$\tau$ skips it also checks $F\ge0$ there.
```
p=21: initial boxes run 252596, skipped sub-boxes recorded 148701
skip reasons: {'y<=1': 63408, 'tau<=tau0': 7872, 'b<=a': 72010, 'y>=sqrt3': 5411}
points checked: 148701, violations: 0
```

### 1.7 Main computation, $p=21$

Command: `cd targets/cww-constant/blind2_code && python3 verify.py 21 3`, with 3 processes. Log `verify_p21.log`:
```
p=21 lambda=1-2^-21 eps=[9.536749985e-7 +/- 2.78e-17], small-tau strips=367 min tau0=0.00168047
initial boxes: 252596  a-range restriction [0,10]
RESULT p=21: verified leaf boxes=112042, failed initial boxes=0, min certified Taylor lower bound=3.627e-15, wall=8s
stats: {'cheap': 48334, 'taylor': 63708, 'skip': 148701, 'split': 8147}
min lower bound attained on box a in [1.169640625,1.170734375], b in [1.172621094,1.173468750], y in [1.1711296,1.1721005], tau in [0.0009434,0.0019141]
failure reasons: certified D<0 at a point: 0, min width: 0, node budget: 0, other: 0
```
Every initial box is certified. The smallest certified lower bound is $3.6\cdot10^{-15}$, on a box that straddles the
small-$\tau$ boundary ($\tau_0\approx0.00186$ there). This is expected, since $D$ is of second order in $\tau$ near the
diagonal.

Together with §§1.3–1.5 this proves the Theorem of §1.0. An earlier run of the same code, before outward rounding was added to
the range conversions, gave the identical result.

### 1.8 Negative control and the threshold in $p$

| p | result of `verify.py p 3` | certified negative points (most negative shown) |
|---|---|---|
| 21 | 0 failed initial boxes | none |
| 22 | 7 failed (2 with certified $D<0$, 5 at minimum width) | $D\le-1.1660\cdot10^{-11}$ at $(a,b)=(1.1307024841308593,\ 1.1787874298095704)$ |
| 23 | 13 failed (2 certified, 11 at minimum width) | $D\le-6.633\cdot10^{-12}$ at $(1.1307018432617189,\ 1.1787883911132813)$ |
| 24 | 44 failed (5 certified, 39 at minimum width) | $D\le-3.169\cdot10^{-11}$ at the same point |
| 30 | **631 failed (239 certified, 392 at minimum width)** | $D\le-5.6360\cdot10^{-11}$ at $(1.1307018432617189,\ 1.1787883911132813)$ |

Logs: `run_p22.log`, `run_p23.log`, `run_p24.log` and `negcontrol_p30.log`.

The fail-fast rule reports the first negative point it meets in each initial box, not the most negative one. The "minimum width"
failures sit on the zero set of $D$.

**Independent cross-check** with `pointcheck.py`, a separate mpmath implementation of $W$ and $D$ at 50 digits:
```
a=1.1307024841308593 in cell [1.130375,1.130703125];  b=1.1787874298095704 in cell [1.17878710937,1.17879736328]
y=1.15441135691 tau=0.0240355270889
  p=inf (lambda=1)  D=-1.1188922e-10     p=21  D=8.8569349e-11     p=22  D=-1.1659972e-11
  p=23  D=-6.1774606e-11                 p=30  D=-1.114977e-10
a=1.1307018432617189, b=1.1787883911132813:  p=inf D=-5.6751324e-11  p=21 D=1.4372059e-10  p=22 D=4.3484597e-11  p=30 D=-5.6359778e-11
a=1.0850843142867088, b=1.1307031199932096:  p=inf D=-9.1262129e-11  p=21 D=9.126189e-11   p=22 D=-1.521693e-16
a=1.0257802429199219, b=1.0310257568359376:  p=inf D=-1.3523348e-14  p=21 D=2.4256756e-12  p=30 D=-8.7592906e-15
```
These agree with the arb certificates ($-1.1660\cdot10^{-11}$, $-5.6360\cdot10^{-11}$, $-1.5217\cdot10^{-16}$ and
$-8.7593\cdot10^{-15}$).

The worst points are **double kinks**: $a$ lies just left of the PL node $1.130703125$, and $b$ just right of the node
$1.178787109375$. There $-\frac12W(a)-\frac12W(b)$ has convex corners.

So the negative control behaves as required: at $p=30$, $U$ is provably not a supersolution and the verifier fails. Moreover
**$p=21$ is the largest admissible exponent for this $W$**, with a pointwise margin of only about $9\cdot10^{-11}$ at the worst
double kink.

(Remark: my preliminary non-rigorous float grid survey suggested that $p\le23$ would pass. It missed these node-aligned minima.
The rigorous verifier corrected it.)

### 1.9 Inputs taken on trust, and caveats

* **P5 (F5) is used in three places:**
  - the exact bridge values, which make the extended bridge chords majorants;
  - the upper bound $W\le1-j2^{-n}$ on bridge cells in the cheap bound;
  - $\mathbb B(a)\le1-a/2$ in case (v).
  Without P5 none of these is available, so the result is conditional on P5, exactly as claimed.
* **The data property (F6)** is taken as given. Only the nodes in $[1,x_v]$ are used.
* **Software trust:** python-flint 0.9.0 (arb ball arithmetic), mpmath 1.3.0 for the cross-checks, Python 3.12.3. The logic of the
  depth-first search and the skip rules is my own code. Besides the proofs above, it was tested by `validate_skips.py` (every
  skipped box) and `validate_leaves.py`.
* **Resources:** the full run takes about 10 s of wall time with 3 processes, and all files are small.

### 1.10 Phase 1 verdict

Claim (2): $c\le1.286114748407$, conditional on P5. It is **reproduced independently**. My certified bound is
$c\le1.2861147484065880\ldots<1.286114748407$, with $U=W((1-2^{-21})\,\cdot)$ verified to be a supersolution.
No error was found in the claim as stated; the choice $p=21$ is exactly the threshold for this $W$.

**Phase 1 verdict: VALID (conditional on P5), level 2.** Phase 1 ends here; it was not modified after Phase 2 began.

---------------------------------------------------------------------------------------------------------------------------

## PHASE 2 (comparison with `constructor_A.md` §4, read only after Phase 1 was complete)

I read only §4 of `constructor_A.md` (lines 152–288). I located it through the section headings and read nothing else in that
file. Phase 1 above was not changed.

### 2.1 Agreement

| item | constructor A, §4 | this reconstruction |
|---|---|---|
| $W$ | PL in $t$ through grid nodes on $[1,x_v]$ with $\omega_0=\frac12$; uncertifiable nodes deleted; **3035 nodes**; $W=\mathbb B$ on $[0,1]$; $c_W\Phi$ tail | same construction, built independently; **3035 nodes** kept |
| $c_W$ | $1.286112477243329\ldots$ | $[1.2861124772433293568\pm4\cdot10^{-20}]$ |
| concavity of $V_W$ (junctions at $x_v$ and $\Phi(1)$) | certified slope chain, $c_W>s_{N-1}$, chord argument at $\Phi(1)$ | identical arguments (Lemma 1(a)) |
| reduction | $D(y,\tau)\ge0$, $m=y/\sqrt{1+\varepsilon\tau^2}$ | same, written in the variables $(a,b)$ |
| automatic regions | $y\le1$, $y\ge x^*$ | same, plus further analytic regions (iii)–(vi) |
| small $\tau$ | supporting line (Lemma 4.4) plus Lemma 4.5 | Jensen step (vii), same as their 4.4, plus my Lemma S |
| $p=21$ | all 192 strips certified, 0 failures | all 252,596 initial boxes certified, 0 failures |
| bound | $1.2861147484065887$ (float, $\Phi$ at $\mathrm{lo}(\lambda\sqrt3)$) | $[1.286114748406588031065\pm3.6\cdot10^{-22}]$ |
| $p=22$ | fails at $y\approx1.0416,\,1.1076,\,1.1307,\,1.1544$ (and near $(1.0011,0.001)$) | fails at $y\approx1.0416,\,1.1076,\,1.1307,\,1.1544$ |

### 2.2 Differences in method (none affects validity)

1. **Coordinates and coverage.**
   - The constructor certifies the whole region $(1,x^*)\times[\tau_0,1)$ in $(y,\tau)$ by boxes, up to $\tau\to1$.
   - I use boxes in $(a,b)$ aligned with the PL nodes and the dyadic bridge cells, so that $W(a)$ and $W(b)$ are single exact lines on
     each leaf. I close the far region with analytic lemmas: (iv) $a\ge\sqrt3$, (v) $a\le1$ with $b\ge10$ (this uses
     $\mathcal A(t)\le2t$ and P5), and (vi) monotonicity in $b$ for $b\ge3$.
2. **Small-$\tau$ lemma.**
   - The constructor's Lemma 4.5 requires $\partial_\tau F>0$ on $(0,\tau_h]$, which gives
     $\tau_0\approx\sqrt{\varepsilon/(1-y^2/3)}$.
   - My Lemma S bounds $F$ itself, giving $\tau_0\approx\sqrt{2\varepsilon/(1-y^2/3)}$. That is $\sqrt2$ larger and within about
     1% of the sharp value.
   - Both are valid.
3. **Box bound.**
   - Theirs: first-order Taylor bound plus a sup-norm Hessian enclosure.
   - Mine: degree-2 Taylor polynomial minimized exactly over the box, minus a third-order Lagrange remainder.
   - Both use the same exact "min of lines" for $W(m)$, which the constructor found essential at straddled nodes. Both use the same
     P5-based bridge chord majorants.
4. **Region $y\ge\sqrt3$.**
   - Their proof uses $W(m)\ge W(y)=c_W\Phi(y)$ and needs no condition on $\lambda$.
   - My case (ii) assumed $m\ge\lambda\sqrt3\ge x_v$. That is correct but unnecessary there; the condition is needed only in the
     final formula $U(\sqrt3)=c_W\Phi(\lambda\sqrt3)$, where it holds.
5. **Negative control.**
   - Theirs: at $p=34$, $U$ lies below a certified lower bound of $\mathbb B$ at one point. At $p=30$ that test was inconclusive.
   - Mine: at $p=30$, a certified $D<0$ at an explicit point.
   - The two approaches are complementary.

### 2.3 Discrepancies found

* **None affecting claim (2).** The construction is the same and the certified bound agrees to all printed digits; both lie below
  $1.286114748407$, with slack $4.1\cdot10^{-13}$.
* **Minor discrepancy, in a remark of §4.5.** The constructor says the five failing strips at $p=22$ are "genuine".
  - Four of the five sites ($y\approx1.0416$, $1.1076$, $1.1307$, $1.1544$) coincide with my failures. At $y\approx1.1544$ and
    $1.1076$, I prove the violation: $D\le-1.166\cdot10^{-11}$ and $D\le-1.52\cdot10^{-16}$ respectively, both confirmed
    independently in mpmath. So $U$ at $p=22$ is provably not a supersolution, and $p=21$ is optimal for this $W$.
  - The fifth site, near $(y,\tau)\approx(1.0011,0.001)$, is **certified $D\ge0$ by my verifier at $p=22$**. In the restricted run
    `python3 verify.py 22 1 1.0 1.004`, the only failures are two minimum-width boxes at the structure point $y\approx1.0416$,
    $\tau\approx0.0425$.
  - So that strip failure is an artifact of the weaker small-$\tau$ bound or box test, not a genuine violation. This changes
    nothing in Theorem 2.
* **Strengthening of §4.6.** The constructor reports the $p=30$ midpoint test as inconclusive. I prove that $U$ at $p=30$ is not a
  supersolution, with certified $D\le-5.636\cdot10^{-11}$ at $(a,b)=(1.1307018432617189,\,1.1787883911132813)$.

### 2.4 Verdict

**Claim (2): $c\le1.286114748407$, conditional on P5 (and on the data property $w_k\le\mathbb B(\xi_k)$ of the lower
certificate). Verdict: VALID, level 2.**

The claim was independently reproduced, with a different verifier design, coordinates, small-$\tau$ lemma and coverage argument.
My certified bound is $c\le1.2861147484065880\ldots$. The dilation exponent $p=21$ is the largest admissible one for this $W$.

---------------------------------------------------------------------------------------------------------------------------

## Appendix: files in `blind2_code/` (all small)

| file | role |
|---|---|
| `wmodel.py` | rigorous $W$: certified hull, lines, $c_W$, bridge $\mathcal A(j2^{-n})$ and the chords |
| `smalltau.py` | Lemma S strips and certified $\tau_0$ |
| `boxes.py` | Taylor arithmetic, exact quadratic minimization, the box verifier |
| `verify.py` | driver: `python3 verify.py P NPROC [amin amax]` |
| `final_bound.py` | arb evaluation of $c_W\Phi(\lambda\sqrt3)/\Phi(\sqrt3)$ |
| `selftest.py`, `validate_leaves.py`, `validate_skips.py` | tests of the verifier |
| `pointcheck.py` | independent mpmath evaluation of $D$ at given points |
| `lemmaS_check.py` | numerical sanity check of Lemma S |
| `explore*.py` | early non-rigorous float exploration; not used in any proof |
| `verify_p21.log`, `run_p22.log`, `run_p23.log`, `run_p24.log`, `negcontrol_p30.log`, `final_bound.log`, `selftest.log`, `validate_skips_p21.log` | outputs quoted above |

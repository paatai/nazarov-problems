# Blind reconstruction A — bergman-angular-mass (N062)

**Level reached: 1** (hypotheses and conclusions only).

Files read: `targets/ROLES.md`, `targets/bergman-angular-mass/blind_statements_A.md`, and
`problems/N062-.../problem.tex` up to the section "Our progress". Files not read: `constructor_A.md`, `NOTE.md`, the audit
files, and `code_A/`. So no comparison with the written proof is made here; that comparison is left to the coordinator.
Code and outputs are in `code_blind_A/`. Rigorous numerics use Arb ball arithmetic (python-flint 0.9.0, 128–160 bits).
Floating-point checks are labelled *non-rigorous*.

## Verdicts

| | verdict | constants / extra hypotheses |
|---|---|---|
| R1 | **[proved]** | as stated; no extra hypothesis (finiteness of $C_{00}$ comes from R2) |
| R2 | **[proved]** | as stated; $g(1.14)=5.0542274131\ldots<5.0543$; $\inf_{\alpha>0}g\in[5.0542262499,\,5.0542263318]$ |
| R3 | **[proved]**, with a **stronger constant** | $C_0\le g(1.14)<5.0543$ via the exact column norm of $2K_\alpha-1$; an elementary route gives $C_0\le5.358$ |
| R4 | **[proved]** | threshold $\arccos\frac1{2C-1}$: $83.69699993^\circ$ for $C=5.0543$, $83.6968991^\circ$ for $C=g(1.14)$; $\delta(\pi/2)\ge0.098927$ |
| R5 | **[proved]** | as stated (it also holds trivially when $\cos\varepsilon\ge 1/C_{00}$) |
| R6 | **[proved]** | existence by compactness, with no explicit $\delta(\varepsilon,r,M)$ (none is claimed) |

## 0. Notation and standard facts

$dA$ is area measure, $d\sigma=dA/\pi$, and for $\alpha\ge0$, $dA_\alpha(w)=(\alpha+1)(1-|w|^2)^\alpha\,d\sigma(w)$. Both are
probability measures on $\mathbb D$. The kernel is $K_\alpha(z,w)=(1-z\bar w)^{-2-\alpha}$, principal branch, using
$\operatorname{Re}(1-z\bar w)>0$. Also ${}_2F_1(a,b;c;x)=\sum_n\frac{(a)_n(b)_n}{(c)_n n!}x^n$, and for $\alpha>0$:
$$G_\alpha(x)={}_2F_1(1-\tfrac\alpha2,1-\tfrac\alpha2;2;x),\qquad g(\alpha)=\frac{2(\alpha+1)\Gamma(\alpha)}{\Gamma(1+\alpha/2)^2}.$$

**F1 (coefficients by integration).** Let $f=\sum a_nz^n\in L^1_a$, $\alpha\ge0$ and $n\ge0$. Then
$\int\bar w^nf\,dA_\alpha=a_n\frac{n!}{(\alpha+2)_n}$ and $\int w^nf\,dA_\alpha=a_0\delta_{n0}$. In particular
$\int f\,dA_\alpha=f(0)$ and $\int_{\mathbb D}f\,dA=\pi f(0)$.
*Proof.* Since $(1-|w|^2)^\alpha\le1$, we have $f\in L^1(dA_\alpha)$. On $|w|=t$,
$\frac1{2\pi}\int_0^{2\pi}e^{\mp in\theta}f(te^{i\theta})\,d\theta$ equals $a_nt^n$ or $a_0\delta_{n0}$. Integrate in polar
coordinates (Fubini applies because $f\in L^1(dA_\alpha)$) and use
$2(\alpha+1)\int_0^1t^{2n+1}(1-t^2)^\alpha dt=\frac{n!}{(\alpha+2)_n}$. $\square$

**F2 (reproducing identities).** For $f\in L^1_a$, $\alpha\ge0$ and $z\in\mathbb D$:
$\int K_\alpha(z,w)f(w)\,dA_\alpha(w)=f(z)$ and $\int K_\alpha(z,w)\overline{f(w)}\,dA_\alpha(w)=\overline{f(0)}$.
*Proof.* For fixed $z$, $K_\alpha(z,w)=\sum_n\frac{(\alpha+2)_n}{n!}z^n\bar w^n$ converges uniformly in $w\in\mathbb D$. Integrate
term by term (dominated convergence) and apply F1. $\square$

With $u=\operatorname{Re}f$ this gives $\int K_\alpha(z,w)u(w)\,dA_\alpha(w)=\tfrac12\big(f(z)+\overline{f(0)}\big)$ and
$\int u\,dA_\alpha=\operatorname{Re}f(0)$. Hence:
$$\text{(F2a) } f(0)=0:\ f(z)=2\!\int\! K_\alpha(z,w)u(w)\,dA_\alpha(w);\qquad
\text{(F2b) } \operatorname{Im}f(0)=0:\ f(z)=\!\int\!\big(2K_\alpha(z,w)-1\big)u(w)\,dA_\alpha(w).$$
Both identities were also checked by quadrature (`sanity_checks.out`, errors around $10^{-10}$).

**F3 (column integrals).** For real $p,q$ and $|w|=s<1$, $x=s^2$:
$\int_{\mathbb D}(1-z\bar w)^{-p}\,\overline{(1-z\bar w)^{-q}}\,d\sigma(z)={}_2F_1(p,q;2;x)$. In particular
$\int|1-z\bar w|^{-2p}d\sigma(z)={}_2F_1(p,p;2;x)$.
*Proof.* Expand $(1-\zeta)^{-p}=\sum\frac{(p)_n}{n!}\zeta^n$ (uniformly on $\overline{\mathbb D}$ for fixed $s$). Use
$\int z^n\bar z^m d\sigma=\frac{\delta_{nm}}{n+1}$ and $(n+1)\,n!=(2)_n$. Also, $|(1-\zeta)^{-p}|^2=|1-\zeta|^{-2p}$ for the
principal branch. $\square$

**F4 (two hypergeometric identities).** Euler's transformation (DLMF 15.8.1): for $x\in[0,1)$,
${}_2F_1(a,b;c;x)=(1-x)^{c-a-b}\,{}_2F_1(c-a,c-b;c;x)$. Gauss's summation (DLMF 15.4.20): if $c-a-b>0$, then
${}_2F_1(a,b;c;1)=\frac{\Gamma(c)\Gamma(c-a-b)}{\Gamma(c-a)\Gamma(c-b)}$, and this equals the limit as $x\to1^-$ (Abel's theorem).

**Lemma K (exact column norm of $K_\alpha$).** For $\alpha>0$ and $|w|^2=x$,
$$(1-x)^\alpha\int_{\mathbb D}|K_\alpha(z,w)|\,d\sigma(z)=G_\alpha(x),$$
and
$$\sup_{0\le x<1}G_\alpha(x)=\lim_{x\to1}G_\alpha(x)=G_\alpha(1)=\frac{\Gamma(\alpha)}{\Gamma(1+\alpha/2)^2}.$$
*Proof.* F3 with $p=1+\alpha/2$ gives ${}_2F_1(1+\frac\alpha2,1+\frac\alpha2;2;x)$. Euler's transformation, with
$c-a-b=-\alpha$, turns this into $(1-x)^{-\alpha}G_\alpha(x)$. The Taylor coefficients
$g_n=\frac{(1-\alpha/2)_n^2}{(2)_nn!}$ are nonnegative, since $(1-\alpha/2)_n$ is real and is squared. So $G_\alpha$ is
nondecreasing and convex, and $G'_\alpha$ is nondecreasing. Gauss's summation with $c-a-b=\alpha>0$ gives the value at
$x=1$. $\square$

## R1 — [proved]

Let $f\in L^1_a$ with $f(0)=0$ and $f\not\equiv0$; the case $f\equiv0$ is trivial. Write $u=\operatorname{Re}f$ and
$\mu=\mu_f$. The zero set of $f$ is null.

**Facts used.**
- (i) By F1, $\int_{\mathbb D}f\,dA=0$, so $\int u\,dA=0$.
- (ii) By the definition of $C_{00}$, $\|u\|_1\ge\|f\|_1/C_{00}$. This is the directional inequality in the direction
  $\theta=0$. Every rotation $e^{-i\theta}f$ is also admissible, but the argument below only needs $\theta=0$.

Let $P=\{u>0\}$ and $N=\{u<0\}$. By (i), $\int_Pu=\int_N|u|=m:=\frac12\|u\|_1$. By (ii), $m\ge\|f\|_1/(2C_{00})$.

**Case $0<\varepsilon\le\pi/2$, $c=\cos\varepsilon\in[0,1)$.** Let $E=f^{-1}(\Sigma_\varepsilon)$; then $E\subseteq P$. On
$P\setminus E$ we have $\varepsilon\le|\arg f|<\pi/2$, so $u\le c|f|$. On $E$ we have $u\le|f|$. On $N$ we have
$|f|\ge|u|$, so $\mu(N)\ge m$. Therefore $\mu(P\setminus E)\le\|f\|_1-\mu(N)-\mu(E)\le\|f\|_1-m-\mu(E)$, and
$$m=\int_Pu\le\mu(E)+c\,\mu(P\setminus E)\le\mu(E)+c\,(\|f\|_1-m-\mu(E)).$$
This gives $(1-c)\mu(E)\ge(1+c)m-c\|f\|_1$. Using $m\ge\|f\|_1/(2C_{00})$, which is allowed because $1+c>0$:
$$\mu(E)\ \ge\ \frac{(1+c)/(2C_{00})-c}{1-c}\|f\|_1=\frac{1-(2C_{00}-1)c}{2C_{00}(1-c)}\,\|f\|_1 .$$

**Case $\pi/2\le\varepsilon\le\pi$, $c\le0$.**
- First bound: $\Sigma_\varepsilon\supseteq\{\operatorname{Re}w>0\}$, so $\mu(\Sigma_\varepsilon)\ge\int_P|f|\ge\int_Pu=m\ge\|f\|_1/(2C_{00})$.
- Second bound: off $E$ (and off the zero set), $\varepsilon\le|\arg f|\le\pi$, so $u\le c|f|=-|c||f|$. Then
  $0=\int u\le\mu(E)-|c|(\|f\|_1-\mu(E))$, i.e. $\mu(E)\ge\frac{|c|}{1+|c|}\|f\|_1$.

At $\varepsilon=\pi/2$ both formulas give $\frac1{2C_{00}}$. The derivation only uses $\|u\|_1\ge\|f\|_1/C_{00}$. Its
per-function version, with $C_{00}$ replaced by $\|f\|_1/\|u\|_1$, was tested on 300 random polynomials with no violation
(minimum slack $0.149$; `sanity_checks.out`).

## R2 — [proved]

Let $f\in L^1_a$, $f(0)=0$, $u=\operatorname{Re}f$ and $\alpha>0$. Starting from (F2a), apply Tonelli and then Lemma K:
$$\|f\|_1\le2\!\int_{\mathbb D}\!|u(w)|\Big(\int_{\mathbb D}|K_\alpha(z,w)|\,dA(z)\Big)dA_\alpha(w)
=2(\alpha+1)\!\int_{\mathbb D}\!|u(w)|\,G_\alpha(|w|^2)\,dA(w)\le 2(\alpha+1)G_\alpha(1)\,\|u\|_1=g(\alpha)\|u\|_1 .$$
So $C_{00}\le g(\alpha)$ for every $\alpha>0$.

The column-norm supremum is computed exactly: $\sup_w(\alpha+1)(1-|w|^2)^\alpha\int|K_\alpha(z,w)|\,d\sigma(z)
=(\alpha+1)\Gamma(\alpha)/\Gamma(1+\alpha/2)^2$. It is approached as $|w|\to1$ and not attained.

**Constants** (Arb, `r2_c00_kernel.out`):
- $g(1)=4/\Gamma(3/2)^2=16/\pi=5.0929581789\ldots$
- $g(1.14)\in 5.05422741311205772904\pm10^{-46}$, which is certified $<5.0543$.
- $\inf_{\alpha>0}g\in[5.0542262499,\ 5.0542263318]$, with minimiser $\alpha^*\approx1.1407800606$. The upper end is
  $g(1.140780061)$.

The lower end is rigorous. On $(0,0.45]$, $g\ge2\cdot0.8856\,(1+1/\alpha)\ge5.707$, using $\Gamma(1+\alpha/2)\le1$ and
$\Gamma(1+\alpha)\ge\min\Gamma>0.8856$. For $\alpha\ge0.45$, $g(\alpha+2)/g(\alpha)=4\alpha(\alpha+3)/(\alpha+2)^2\ge1$,
which reduces everything to $[0.45,2.45]$. That interval is covered by an adaptive mean-value bound with an Arb
enclosure of $g'$.

## R3 — [proved], with the stronger constant $C_0\le g(1.14)<5.0543$

Let $\operatorname{Im}f(0)=0$ and $u=\operatorname{Re}f$. From (F2b) and Tonelli,
$$C_0\le(\alpha+1)\sup_{0\le x<1}\Phi_\alpha(x),\qquad \Phi_\alpha(x)=(1-x)^\alpha\!\int_{\mathbb D}|2K_\alpha(z,w)-1|\,d\sigma(z),\quad |w|^2=x .$$
By rotation invariance, $\Phi_\alpha$ depends only on $|w|$.

**(A) Elementary route: $C_0\le5.358$.** Since $|2K-1|\le2|K|+1$, Lemma K gives
$\Phi_\alpha\le h_\alpha(x):=2G_\alpha(x)+(1-x)^\alpha$, with $h_\alpha(0)=3$. For $0<\alpha\le1$ the claim is
$\sup_{[0,1)}h_\alpha=3$, certified in three regions:
- On $[0,x_0]$: $G_\alpha(x)-1\le x\,\frac{G_\alpha(x_0)-1}{x_0}$ (because $(G_\alpha-1)/x$ is nondecreasing), and
  $(1-x)^\alpha\le1-\alpha x$ (concavity). So $h_\alpha\le3$ once $2(G_\alpha(x_0)-1)\le\alpha x_0$.
- On $[x_0,x_1]$: on each piece $[a,b]$, $h_\alpha\le2G_\alpha(b)+(1-a)^\alpha$.
- On $[x_1,1)$: $h_\alpha\le2G_\alpha(1)+(1-x_1)^\alpha$.

All three regions are certified with Arb (`r3_c0_bound.out`) for these values:

| $\alpha$ | $x_0$ | $1-x_1$ | max certified bound on $[x_0,1)$ | resulting bound |
|---|---|---|---|---|
| 0.786 | 0.9 | $5\cdot10^{-4}$ | 2.99849 | $C_0\le3(1+\alpha)=5.358$ |
| 0.79 | 0.9 | $4\cdot10^{-3}$ | 2.99763 | $C_0\le5.37$ |
| 0.87 | 0.9 | $10^{-3}$ | 2.79047 | $C_0\le5.61<5.6114$ |

On $[0,x_0]$ the bound is $3-x\cdot(\text{positive slope})$, so equality $h_\alpha=3$ holds only at $x=0$.

The best this route can give is $3(1+\alpha_c)\approx5.3536$, where $\alpha_c\approx0.784547$ solves $2G_\alpha(1)=3$
(non-rigorous root).

**(B) Exact column norm of $2K_\alpha-1$: $\sup_x\Phi_\alpha(x)=2G_\alpha(1)$, hence $C_0\le g(\alpha)$.**

The lower bound $\sup\Phi_\alpha\ge2G_\alpha(1)$ follows from $\Phi_\alpha\ge2G_\alpha(x)-(1-x)^\alpha\to2G_\alpha(1)$.

For the upper bound, two estimates are used:
- **(I) Weighted Cauchy–Schwarz.** With weight $|1-z\bar w|^\beta$ ($\beta$ any real number),
  $\int|F|\,d\sigma\le(\int|F|^2|1-z\bar w|^\beta d\sigma)^{1/2}(\int|1-z\bar w|^{-\beta}d\sigma)^{1/2}$. Expand
  $|2K-1|^2=4|K|^2-4\operatorname{Re}K+1$ and write $|1-\zeta|^\beta=(1-\zeta)^{\beta/2}\overline{(1-\zeta)^{\beta/2}}$.
  Then F3 gives, with $c=2+\alpha-\beta/2$ and $F(p,q)={}_2F_1(p,q;2;x)$:
$$\Phi_\alpha(x)\le B_\beta(x):=(1-x)^\alpha\sqrt{F(\tfrac\beta2,\tfrac\beta2)\,\big[4F(c,c)-4F(c,-\tfrac\beta2)+F(-\tfrac\beta2,-\tfrac\beta2)\big]} .$$
  At $x=0$ this equals 1.
- **(II) Near $x=1$, for $\alpha\ge1$.** Here $h_\alpha\le2G_\alpha(1)$ on $[x_2,1)$ as soon as
  $(1-x_2)^{\alpha-1}\le2G'_\alpha(x_2)$. This holds because $G_\alpha(1)-G_\alpha(x)\ge(1-x)G'_\alpha(x)$ with $G'_\alpha$
  nondecreasing, and $G_\alpha'(x)=\frac{(1-\alpha/2)^2}{2}{}_2F_1(2-\frac\alpha2,2-\frac\alpha2;3;x)$.

Certified with Arb (`r3_c0_exact_kernel.out`). Region (I) uses 4000 ball pieces of $[0,x_2]$, with $x_2=0.95$:

| $\alpha$ | $\beta$ | $2G_\alpha(1)$ | (I) max of $B_\beta$ | (II) check | result |
|---|---|---|---|---|---|
| 1.14 | 3.1 | 2.3617885 | 2.33519 | $0.65744\le0.79590$ | $C_0\le g(1.14)=5.0542274<5.0543$ |
| 1.140780061 | 3.1 | 2.3609274 | 2.33451 | $0.65590\le0.79361$ | $C_0\le5.05422633174$ |
| 1 | 2.9 | 2.5464791 | 2.48735 | $1\le1.31600$ | $C_0\le16/\pi$ |

$\beta=2+\alpha$ exactly is avoided because it puts Arb's $1-x$ transformation on a Gamma pole; any real $\beta$ is allowed.
A floating-point quadrature of $\Phi_\alpha$ (`phi_quadrature_check.out`) confirms $\Phi_\alpha\le B_\beta$ and
$\Phi_\alpha\le h_\alpha$ at sample points.

So the bound for $C_0$ matches the R2 bound for $C_{00}$: $C_{00}\le C_0\le5.05422634$. The stated $5.6114$ follows a
fortiori. No extra hypothesis is needed.

## R4 — [proved]

Let $C$ be any proven upper bound for $C_{00}$. The function
$C\mapsto\frac{1-(2C-1)c}{2C(1-c)}=\frac{1+c}{2C(1-c)}-\frac c{1-c}$ is decreasing for $c\in[0,1)$, and $1/(2C)$ is
decreasing too, so R1 stays valid with $C_{00}$ replaced by $C$. This gives:
- for $\varepsilon\in(\varepsilon^*,\pi/2]$: $\delta(\varepsilon)\ge\frac{1-(2C-1)\cos\varepsilon}{2C(1-\cos\varepsilon)}>0$;
- for $\varepsilon\in[\pi/2,\pi)$: $\delta(\varepsilon)\ge\max\big(\frac1{2C},\frac{|\cos\varepsilon|}{1+|\cos\varepsilon|}\big)$.

**Exact threshold:** $\cos\varepsilon^*=\frac1{2C-1}$, i.e. $\varepsilon^*=\frac\pi2-\arcsin\frac1{2C-1}$. Equivalently, the
opening $2\varepsilon$ must exceed $\pi-2\arcsin\frac1{2C_{00}-1}$, which is the problem sheet's expression with
$C_{00}$ in place of $C_0$.

Values (Arb, `r4_threshold.out`):

| $C$ | $\varepsilon^*$ |
|---|---|
| $5.0543$ | $83.69699993^\circ\pm5\cdot10^{-9}$, below $83.70^\circ$ by only $7\cdot10^{-8}$ degrees |
| $g(1.14)$ | $83.6968991^\circ$ |
| $\inf_\alpha g$ (best the R1+R2 method can give) | $[83.6968974^\circ,\,83.6968976^\circ]$ |

So the stated "$\varepsilon>83.70^\circ$" is correct.

Explicit bounds with $C=g(1.140780061)$:
- $\delta(\pi/2)\ge\frac1{2C}=0.0989271$; with $C=5.0543$ it is $0.0989257$. Both are $\ge0.0989$.
- At $\varepsilon=83.70^\circ, 84^\circ, 85^\circ, 88^\circ$ the bound is
  $5.45\cdot10^{-5},\ 0.00529,\ 0.0223,\ 0.0699$ respectively.
- For $\varepsilon\ge96.30^\circ$ the term $|\cos\varepsilon|/(1+|\cos\varepsilon|)$ dominates; e.g. it is $1/3$ at
  $120^\circ$.

## R5 — [proved]

Let $f(0)=0$ and $c=\cos\varepsilon$.
- If $\varepsilon>\pi/2$, then $\Sigma_\varepsilon\cup-\Sigma_\varepsilon=\mathbb C\setminus\{0\}$. So
  $\mu=\|f\|_1\ge\frac{1/C_{00}-c}{1-c}\|f\|_1$, because $C_{00}\ge1$.
- If $0<\varepsilon\le\pi/2$, then $w\ne0$ lies in $\Sigma_\varepsilon\cup-\Sigma_\varepsilon$ iff
  $|\operatorname{Re}w|>c|w|$. Let $D=f^{-1}(\Sigma_\varepsilon\cup-\Sigma_\varepsilon)$. Off $D$, $|u|\le c|f|$, so
  $\|f\|_1/C_{00}\le\|u\|_1\le\mu(D)+c(\|f\|_1-\mu(D))$. This gives
  $\mu(D)\ge\frac{1/C_{00}-c}{1-c}\|f\|_1$.

The hypothesis $\cos\varepsilon<1/C_{00}$ only makes the bound positive. The same proof works with $C_0$ for
$\operatorname{Im}f(0)=0$.

## R6 — [proved] (existence; constant not explicit)

**Part 1.** Two facts are needed:
- *Normal family.* For $f\in L^1_a$, sub-mean-value on $D(z,1-|z|)$ gives $|f(z)|\le\|f\|_1/(\pi(1-|z|)^2)$.
- *Lower semicontinuity.* If $f_k\to f$ pointwise, then
  $|f|\mathbf 1_{\Sigma_\varepsilon}(f)\le\liminf_k|f_k|\mathbf 1_{\Sigma_\varepsilon}(f_k)$ pointwise, because
  $\Sigma_\varepsilon$ is open.

Suppose the infimum over the class is $0$. Take $f_k$ in the class with $\|f_k\|_1=1$ and
$\mu_{f_k}(\Sigma_\varepsilon)\to0$. By Montel's theorem, a subsequence converges locally uniformly to an analytic $f$
with $f(0)=0$. Uniform convergence on $\overline{r\mathbb D}$ gives $\|f\|_{L^1(r\mathbb D)}\ge1/M$, so $f\not\equiv0$.
Fatou's lemma on each $\rho\mathbb D$, $\rho<1$, gives $\int_{\rho\mathbb D}|f|\mathbf 1_{\Sigma_\varepsilon}(f)\,dA=0$.
So the open set $f^{-1}(\Sigma_\varepsilon)$ is null, hence empty. But $f$ is non-constant with $f(0)=0$, so by the open
mapping theorem $f(\mathbb D)$ contains a disc around $0$, and that disc meets $\Sigma_\varepsilon$. This is a
contradiction. Hence $\delta(\varepsilon,r,M)>0$.

**Part 2** (degree $n\ge1$; for $n=0$ the class is empty). On the unit sphere $\{\|p\|_1=1\}$ of the finite-dimensional
space $\operatorname{span}(z,\dots,z^n)$, which is compact, the map $p\mapsto\mu_p(\Sigma_\varepsilon)$ is lower
semicontinuous by the same Fatou argument. So it attains its minimum at some $p^*$. That minimum is positive, because
$p^*\not\equiv0$, $p^*(0)=0$, and the open mapping argument above shows $(p^*)^{-1}(\Sigma_\varepsilon)$ is a non-empty
open set, on which $|p^*|>0$.

**Remark.** $\delta_n(\varepsilon)\downarrow\delta(\varepsilon)$ as $n\to\infty$. Dilations $f(\rho z)$ followed by Taylor
truncation approximate $f$ in $L^1$ while keeping $f(0)=0$. Also, $f\mapsto\mu_f(\Sigma_\varepsilon)$ is
$L^1$-continuous at $f\not\equiv0$, because $f^{-1}(\partial\Sigma_\varepsilon)$ lies in the zero set of $f$ together with
the zero sets of the non-constant harmonic functions $\operatorname{Im}(e^{\mp i\varepsilon}f)$, which are null. So the
open question is equivalent to $\inf_n\delta_n(\varepsilon)>0$.

## Code (`code_blind_A/`)

| file | rigorous? | what it gives |
|---|---|---|
| `r2_c00_kernel.py` → `.out` | yes (Arb) | $g(1)=16/\pi$; $g(1.14)<5.0543$; enclosure of $\inf_\alpha g$ |
| `r3_c0_bound.py` → `.out` | yes (Arb) | route (A): $\sup h_\alpha=3$ at $\alpha=0.786$, $0.79$, $0.87$ |
| `r3_c0_exact_kernel.py` → `.out` | yes (Arb) | route (B): $\sup\Phi_\alpha=2G_\alpha(1)$ at $\alpha=1.14$, $1.140780061$, $1$ |
| `r4_threshold.py` → `.out` | yes (Arb) | thresholds $\varepsilon^*$, $\delta(\pi/2)$, table of explicit lower bounds |
| `sanity_checks.py` → `.out` | no | F2a/F2b identities, F3 column norm, per-function R1/R5 on random polynomials |
| `phi_quadrature_check.py` → `.out` | no | quadrature of $\Phi_\alpha$ against $B_\beta$, $h_\alpha$ and $2G_\alpha(1)$ |

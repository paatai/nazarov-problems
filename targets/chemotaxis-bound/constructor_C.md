# Constructor C (third pass) — chemotaxis-bound, Problem prob:radial

Status: version 1, complete for this pass. All claims await hostile audit and blind reconstruction.

Notation as in `paper/chemotaxis-bound/main.tex` (version 2): $\mu=\gamma/8$, $r_1=2^{-1/2}$, $m(r)=re^{H(r)}$,
$s(r)=\int_{r_1}^r dv/m(v)$, $q_t$ = transition density of the radial process $R$ w.r.t. $m$, $D_t(r_0,r)=e^{H(r)}q_t(r_0,r)$,
$\tau_a$ = hitting time of $a$ by $R$, $a_K=r_1+K\gamma^{-1/2}$, and
$p_1(x,y)=\frac12(x/y)^{\mu/2}e^{-(x+y)/2}I_\mu(\sqrt{xy})$.

## 0. Summary

- (F2a) holds for ALL $x,y>0$ with the sharp constant $C_2=(2\sqrt{2\pi})^{-1}$, and (F2b) holds with $C_2'=(2\sqrt e)^{-1}$:
  both from the Poisson–Gamma mixture formula
  $$p_1(x,y)=\tfrac12\sum_{j\ge0}\pi_{y/2}(j)\,g_{\mu+j+1}(x/2),$$
  where $\pi_v(j)=e^{-v}v^j/j!$ and $g_\alpha(u)=u^{\alpha-1}e^{-u}/\Gamma(\alpha)$. [proved, §1]
- Hence **Conjecture conj:F** holds with $C_F=(1+\sqrt{2/\pi}\gamma^{-1/2})e^{-1/2}\le0.655$. The flux identity of
  Proposition prop:Freduction is proved via Laplace transforms. [proved, §2]
- **Conjecture conj:L(iii)**, in a stronger form: for $\gamma\ge100$, $a\in[a_1,1)$ with $a_1=r_1+\gamma^{-1/2}$ (so all $a\ge a_2$), and
  $r_0\in(a,1]$, the law of $\tau_a$ on $[\frac14,\infty)$ has density at most $\varepsilon(\gamma)\le51.4$, an absolute constant; this
  decreases superexponentially ($\varepsilon(400)\le0.015$). The proof uses Girsanov at the lag $16\gamma^{-2}$, uniformly in the
  starting point, plus an exponential tail bound by pathwise comparison. [proved, §3]
- **Universal on-diagonal bound** $D_u(x,x)=e^{H(x)}q_u(x,x)\le8x^{-2}+4x^{-1}u^{-1/2}$ for EVERY $x>0$, $u>0$, $\gamma>0$: the proof of
  Theorem thm:F only needs $H$ nonincreasing. [proved, §4]
- **Main result:** for $\gamma\ge100$, $\sup_{t\ge1}\|P_t\|^{\rm rad}_{1\to\infty}\le\max\{320,\,10.7+9.7\gamma^{1/4}\}$, which is
  the exact order $\gamma^{1/4}$ by Corollary cor:B. The proof uses first passage at the target (or at $a_1$ for targets in the layer),
  the on-diagonal bound, and a density bound $7.76\gamma^{1/2}$ for $\tau_a$ that comes from conj:F and (iii). It does not use conj:L(ii),
  Lemma lem:transit, Lemma lem:W's bound, or Propositions prop:A and prop:Aa, so it rests on no hostile-only item. [proved, §5]
- **Conjecture conj:L(ii):**
  - The form without the exponential factor holds for all $a\ge r_1$ (this is all Remark rem:conditional needs). [proved, §6.1]
  - (ii) with the factor $e^{-0.16(H(0)-H(a))}$ and $C=98$ holds for $a\in[a_2,1]$. [proved, §6.3]
  - As stated, (ii) fails for large $a$: the right exponent is $H(a')-H(a)$, which stays bounded as $a\to\infty$. [numerical + heuristic, §6.4]
  - The corrected form holds for $a\ge2-r_1$. [proved, §6.4]
  - The corrected form is open on $1<a<2-r_1$, where the smallest missing lemma (M) is stated. [open]

## 1. The Bessel bounds (F2a), (F2b)  [proved]

**Lemma 1.1 (Poisson–Gamma mixture).** For $\mu>0$ and $x,y>0$,
$$p_1(x,y)=\frac12\sum_{j\ge0}\pi_{y/2}(j)\,g_{\mu+j+1}(x/2),\qquad \sum_{j\ge0}g_{\mu+j+1}(x/2)=P(\mu,x/2)\le1,$$
where $P(\mu,z)=\gamma(\mu,z)/\Gamma(\mu)$ is the regularized lower incomplete gamma function.

*Proof.* Insert the power series $I_\mu(z)=\sum_{j\ge0}(z/2)^{2j+\mu}/(j!\,\Gamma(j+\mu+1))$ (DLMF 10.25.2) with $z=\sqrt{xy}$:
$(x/y)^{\mu/2}(xy/4)^{j+\mu/2}=(x/2)^{\mu+j}(y/2)^j$, so
$p_1(x,y)=\frac12\sum_j e^{-y/2}\frac{(y/2)^j}{j!}\cdot e^{-x/2}\frac{(x/2)^{\mu+j}}{\Gamma(\mu+j+1)}$ (all terms are nonnegative).
The second identity is DLMF 8.7.1: $\gamma^*(a,z)=e^{-z}\sum_{k\ge0}z^k/\Gamma(a+k+1)$ and $P(a,z)=z^a\gamma^*(a,z)$. ∎

(Probabilistically: $\int p_1(x,y)\,dy=P(\mu,x/2)=\mathbb P(G_\mu<x/2)=\mathbb P_x(T_0>1)$, the mass check of constructor B.)

**Proposition 1.2 ((F2a) everywhere).** For all $\mu>0$, $x,y>0$: $\;p_1(x,y)\le \dfrac{1}{2\sqrt{2\pi\mu}}$.

*Proof.* For $\beta>0$, $\sup_{u>0}g_{\beta+1}(u)=g_{\beta+1}(\beta)=\beta^\beta e^{-\beta}/\Gamma(\beta+1)\le(2\pi\beta)^{-1/2}$, by
$\Gamma(\beta+1)=\beta\Gamma(\beta)>\sqrt{2\pi\beta}\,\beta^\beta e^{-\beta}$ (DLMF 5.6.1, valid for all real $\beta>0$). With
$\beta=\mu+j\ge\mu$ every factor $g_{\mu+j+1}(x/2)$ is $\le(2\pi\mu)^{-1/2}$, and $\sum_j\pi_{y/2}(j)=1$. ∎

The constant is sharp: at $x=2\mu$, $y\downarrow0$, $p_1\to\frac12 g_{\mu+1}(\mu)\sim(2\sqrt{2\pi\mu})^{-1}$.

**Lemma 1.3.** For all $v>0$ and integers $j\ge0$: $\sqrt v\,\pi_v(j)\le c_0:=(2e)^{-1/2}=0.42888\ldots$

*Proof.* For fixed $j$, $\max_{v>0}v^{j+1/2}e^{-v}/j!=c_j:=(j+\frac12)^{j+1/2}e^{-(j+1/2)}/\Gamma(j+1)$. $c_0=(2e)^{-1/2}$,
$c_1=(3/2)^{3/2}e^{-3/2}=0.40991$. For $j\ge2$ put $m=j+1\ge3$. By $\log\Gamma(m)\ge(m-\frac12)\log m-m+\frac12\log2\pi$ (DLMF 5.6.1)
and $\log(1-x)\le-x-x^2/2$,
$\log c_j\le(m-\frac12)\log(1-\frac1{2m})+\frac12-\frac12\log2\pi\le\frac1{8m}+\frac1{16m^2}-\frac12\log2\pi\le-0.8703$, so
$c_j\le0.4189<c_0$. ∎

**Proposition 1.4 ((F2b)).** For all $\mu>0$, $x,y>0$: $\;p_1(x,y)\le\dfrac{1}{2\sqrt e}\,y^{-1/2}$  ($C_2'=0.30327$).

*Proof.* By Lemmas 1.1 and 1.3, $p_1(x,y)\le\frac12\,c_0\,(y/2)^{-1/2}\sum_jg_{\mu+j+1}(x/2)\le\frac{c_0}{\sqrt2}y^{-1/2}$. ∎

**Numerical checks** [numerical] (`code_C/check_F2.py`, `code_C/check_F2b.py`; outputs `check_F2_out.txt`, `check_F2b_out.txt`).
- The mixture formula agrees with the Bessel formula to 28–31 digits (mpmath, 30 digits) at five points, $\mu=12.5$–$1250$.
- $\sqrt\mu\,\sup_{x,y}p_1=0.198146,\ 0.199338,\ 0.199458,\ 0.199470$ for $\mu=12.5,\ 125,\ 1250,\ 12500$ (bound $0.199471$); on
  $x>2(\mu+1)$: $0.190755,\ 0.198379,\ 0.199298,\ 0.199453$. (log $I_\mu$ by Olver's expansion with $u_1$–$u_4$ for $\mu\ge100$,
  checked against mpmath to $2\cdot10^{-12}$.)
- **Correction to a numerical remark of the paper** (line 1001, "$\sup_{x,y}\sqrt y\,p_1(x,y)\le0.1962$, so $C_2'=0.197$ would do").
  Along $x=y\to\infty$, $\sup_y\sqrt y\,p_1(x,y)$ increases to $(8\pi)^{-1/2}=0.199471$: for $\mu=12.5$ it is $0.198255$ at
  $x=10^3$ (confirmed with mpmath), $0.199459$ at $x=10^5$, $0.199471$ at $x=10^8$. (Heuristically $Y_1\approx N(x,4x)$ for large
  $x$.) So $\sup\sqrt y\,p_1\ge0.19947>0.1962$. This is harmless: $C_2'=0.19947$ would give $C_F\le0.431$, and our proved
  $C_2'=0.30327$ gives $C_F\le0.655$.

**Remark (BESQ density with negative dimension).** The paper takes the formula for $p_t$ from [RY, Ch. XI]. A short justification:
$Y$ (BESQ$^{2-2\mu}$, solution of $dY=(2-2\mu)dt+2\sqrt{|Y|}d\beta$) satisfies $\mathcal G y^\mu=0$ for
$\mathcal G=2y\partial_y^2+(2-2\mu)\partial_y$, and $Y_{t\wedge T_0}^\mu$ is a true martingale (it is dominated by $(Y^{(0)})^\mu$,
$Y^{(0)}$ the BESQ$^0$ process driven by the same $\beta$, which has moments of all orders). Under
$(Y_{t\wedge T_0}/x)^\mu\cdot\mathbb P_x$, Girsanov's theorem turns $Y$ into BESQ$^{2+2\mu}$, whose density is given by [RY, XI.1.4]
($\delta=2+2\mu>0$). Hence $p_t(x,y)=(x/y)^\mu q^{(2+2\mu)}_t(x,y)$, which is the displayed formula.

## 2. Conjecture conj:F  [proved]

We use the proof of Proposition prop:Freduction (paper, lines 982–1000). Its Step 1 (Markov property at time $s-h$) and its case
analysis are elementary; we re-check them below. Its flux identity was justified there by "standard regularity of $u$ up to the
boundary"; we replace that by a Laplace-transform argument that needs only explicit Bessel functions.

Let $Y$ be BESQ$^{2-2\mu}$, $\mu=\gamma/8$, $T:=T_{1/2}$ its hitting time of $\frac12$, and $\mathbb P_y$ the law from $y>\frac12$.
Define the measure $\Phi(dh):=\int_{1/2}^\infty\mathbb P_y(T\in dh)\,dy$ on $(0,\infty)$ (no atom at $0$, and $T<\infty$ a.s. since
$T\le T_0<\infty$).

**Lemma 2.1 (flux bound).** $\Phi$ has a density $\Phi'$ with $2\mu\le\Phi'(h)\le2\mu+(\pi h)^{-1/2}$ for a.e. $h>0$.

*Proof.* (a) *Laplace transform of the hitting time.* Fix $\lambda>0$ and put $\phi(y):=y^{\mu/2}K_\mu(\sqrt{2\lambda y})$. With
$z=\sqrt{2\lambda y}$ and $w(z)=z^\mu K_\mu(z)$ one has $\mathcal G\phi-\lambda\phi=c\,\lambda\,(w''+\frac{1-2\mu}zw'-w)=0$
(the equation $z^2w''+(1-2\mu)zw'-z^2w=0$ for $w=z^\mu\mathscr Z_\mu(z)$, DLMF 10.13 with $\lambda=i$). By DLMF 10.29.4,
$(z^\mu K_\mu)'=-z^\mu K_{\mu-1}<0$, so $\phi>0$ is decreasing, and $\phi(y)\to0$, $y\phi'(y)\to0$ exponentially as $y\to\infty$
($K_\nu(z)\sim\sqrt{\pi/2z}\,e^{-z}$). By Itô's formula $e^{-\lambda(t\wedge T)}\phi(Y_{t\wedge T})$ is a local martingale bounded by
$\phi(\frac12)$, hence a martingale, and letting $t\to\infty$ gives $\psi(y):=\mathbb E_ye^{-\lambda T}=\phi(y)/\phi(\frac12)$.

(b) *Integration of the ODE.* $\mathcal G\psi=\lambda\psi$ reads $(2y\psi')'-2\mu\psi'=\lambda\psi$. Integrating over $(\frac12,\infty)$ and
using $\psi(\frac12)=1$, $\psi(\infty)=0$, $y\psi'(y)\to0$:
$$\int_0^\infty e^{-\lambda h}\,\Phi(dh)=\int_{1/2}^\infty\psi(y)\,dy=\frac{2\mu+|\psi'(\frac12)|}{\lambda}$$
(the first equality is Tonelli).

(c) *The boundary derivative.* $|\psi'(\frac12)|=\lim_{y\downarrow1/2}(1-\psi(y))/(y-\frac12)$, and
$(1-\psi(y))/\lambda=\int_0^\infty e^{-\lambda h}\mathbb P_y(T>h)\,dh$. Put $g_y(h):=\mathbb P_y(T>h)/(y-\frac12)$. We claim
$0\le g_y(h)\le(\pi h)^{-1/2}$. Let $Y^{(0)}$ be BESQ$^0$ from $y$ driven by the same Brownian motion. Pathwise uniqueness holds
(Yamada–Watanabe, $|2\sqrt{|u|}-2\sqrt{|v|}|^2\le4|u-v|$) and the drifts are the constants $2-2\mu\le0$, so the comparison theorem
[RY, IX.3.7] gives $Y\le Y^{(0)}$, hence $T\le T^{(0)}:=T_{1/2}(Y^{(0)})$. By Dambis–Dubins–Schwarz [RY, V.1.7],
$Y^{(0)}_t=W(A_t)$ with $W$ a Brownian motion from $y$ and $A_t=\int_0^t4Y^{(0)}_v\,dv$; on $\{T^{(0)}>h\}$ we have $A_h\ge2h$ and
$W>\frac12$ on $[0,A_h]$. So $\mathbb P_y(T>h)\le\mathbb P(\min_{[0,2h]}W>\frac12)=\mathbb P(|N|<(y-\frac12)/\sqrt{2h})\le
(y-\frac12)/\sqrt{\pi h}$ (reflection principle).

(d) *Identification.* Take $y_n\downarrow\frac12$ and $g_n:=g_{y_n}$. The measures $g_n(h)\,dh$ are dominated by $(\pi h)^{-1/2}dh$, so
(Helly) a subsequence converges vaguely on $(0,\infty)$ to a measure $\nu\le(\pi h)^{-1/2}dh$, i.e. $\nu=g(h)\,dh$ with
$0\le g\le(\pi h)^{-1/2}$; by the domination $(\pi h)^{-1/2}e^{-\lambda h}\in L^1$, $\int e^{-\lambda h}g_n\,dh\to\int e^{-\lambda h}g\,dh$
along it. With (b), (c): $\int e^{-\lambda h}\Phi(dh)=\int e^{-\lambda h}(2\mu+g(h))\,dh$ for every $\lambda>0$. Laplace transforms
determine locally finite measures on $[0,\infty)$ [Feller II, XIII.1, Thm. 1a], so $\Phi(dh)=(2\mu+g(h))\,dh$. ∎

**Theorem 2.2 (Conjecture conj:F).** Let $\gamma\ge100$ and $y_0>\frac12$. The law of $T_{1/2}$ under $\mathbb P_{y_0}$ has a density
$f(s;y_0)$ with
$$s\,f(s;y_0)\le C_F\gamma^{1/2}\quad(s>0),\qquad C_F:=2\Big(1+\sqrt{2/\pi}\,\gamma^{-1/2}\Big)\frac1{2\sqrt e}\le0.655 .$$

*Proof.* *Step 1 (Markov at $s-h$).* For $0<h<s$ and $\eta>0$, the Markov property at time $s-h$ gives
$\mathbb P_{y_0}(T\in[s,s+\eta])=\mathbb E_{y_0}[\mathbb P_{Y_{s-h}}(T\in[h,h+\eta]);T>s-h]$. On $\{T>s-h\}$ the law of $Y_{s-h}$ is
at most the law of $Y_{s-h}$ on $\{T_0>s-h\}$, which has density $p_{s-h}(y_0,\cdot)$, and it is carried by $(\frac12,\infty)$. So,
by Lemma 2.1,
$$\mathbb P_{y_0}(T\in[s,s+\eta])\le\sup_{y>1/2}p_{s-h}(y_0,y)\ \Phi([h,h+\eta])\le\eta\,\sup_{y>1/2}p_{s-h}(y_0,y)\,\big(2\mu+(\pi h)^{-1/2}\big).$$
Hence the distribution function of $T$ is locally Lipschitz on $(0,\infty)$, and for a.e. $s$ and every $h\in(0,s)$
(take $h$ in a countable dense set and use the continuity in $h$ of the bounds below)
$f(s)\le\sup_{y>1/2}p_{s-h}(y_0,y)\,(2\mu+(\pi h)^{-1/2})$.

*Step 2 ($s\ge2/\mu$, $h=1/\mu$).* By scaling, $p_{s-h}(y_0,y)=(s-h)^{-1}p_1(\cdot,\cdot)\le C_2\mu^{-1/2}/(s-h)\le2C_2\mu^{-1/2}/s$
(Proposition 1.2, $C_2=(2\sqrt{2\pi})^{-1}$). So $sf(s)\le2C_2(2\sqrt\mu+\pi^{-1/2})=2C_2(\gamma^{1/2}/\sqrt2+\pi^{-1/2})
\le1.527\,C_2\gamma^{1/2}\le0.305\gamma^{1/2}$ for $\gamma\ge100$.

*Step 3 ($s<2/\mu$, $h=s/2$).* By scaling and Proposition 1.4, for $y\ge\frac12$:
$p_{s/2}(y_0,y)=\frac2sp_1(\frac{2y_0}s,\frac{2y}s)\le\frac2sC_2'(\frac{2y}s)^{-1/2}\le2C_2's^{-1/2}$. So
$sf(s)\le2C_2'(2\mu s^{1/2}+\sqrt{2/\pi})\le2C_2'(\gamma^{1/2}+\sqrt{2/\pi})$, since $2\mu s^{1/2}<2\mu\sqrt{2/\mu}=\gamma^{1/2}$.
With $C_2'=(2\sqrt e)^{-1}$ this is $C_F\gamma^{1/2}$, and $C_F\le2(1.0798)(0.30327)\le0.655$ for $\gamma\ge100$.

The density version: the bound holds for a.e. $s$, and we may choose the version of $f$ bounded by $C_F\gamma^{1/2}/s$ everywhere. ∎

**Remark 2.3.** The paper's Remark rem:conditional uses Conjecture conj:F in two forms, both now proved:
(a) for $r_0>1$, the law of $\tau_1$ under $\mathbb P_{r_0}$ has density $\le C_F\gamma^{1/2}/s$ (it is $T_{1/2}$ from $y_0=r_0^2/2$,
proof of Lemma lem:W); (b) for $a>1$ and $r_0>a$, $\tau_a=a^2T'_{1/2}$ with $T'_{1/2}$ the hitting time of $\frac12$ by BESQ$^{2-2\mu}$
from $r_0^2/(2a^2)>\frac12$ (scaling, [RY, XI.1.6]: $c^{-1}Y_{ct}$ is BESQ$^{2-2\mu}$ from $y_0/c$), so the law of $\tau_a$ has density
$\le a^{-2}C_F\gamma^{1/2}/(s/a^2)=C_F\gamma^{1/2}/s$.

## 3. Item (iii) of Conjecture conj:L  [proved, in a stronger form: the density is bounded by an absolute constant]

Throughout, $\gamma\ge100$, $\kappa=\gamma(1+r_1)/2$, and $a_1:=r_1+\gamma^{-1/2}$ (so $a_1\le a_2:=r_1+2\gamma^{-1/2}$, and
$a_1\le r_1+0.1$, so that Theorem thm:layer and Proposition prop:Aa apply with $K=1$ on $(r_1,a_1]$). We use from the paper:
$|H'(r)|\le\gamma(r-r_1)$ for $r\ge r_1$; $b(r)\le\sqrt2-\kappa(r-r_1)$ on $[r_1,1]$ (eq:b2); $b(r)=(1-\gamma/4)/r$ for $r\ge1$; and
$V:=b^2/4+b'/2\ge-(\gamma/2+1)$ on $(r_1,\infty)\setminus\{1\}$ (Step 1 of Lemma lem:H).

**Lemma 3.2 (Girsanov bound at an arbitrary level).** Let $\gamma>8$, $a\ge r_1$, $x>a$, $d:=x-a$, and
$$\Psi^a_x(t):=\Big(\frac{m(a)}{m(x)}\Big)^{1/2}e^{(\gamma/2+1)t}\,\frac{d}{2\sqrt\pi\,t^{3/2}}\,e^{-d^2/(4t)} .$$
Then $\mathbb P_x(\tau_a\in A)\le\int_A\Psi^a_x(t)\,dt$ for every Borel $A\subset(0,\infty)$.

*Proof.* Step 2 of the proof of Lemma lem:H with $r_1$ replaced by $a$: let $\bar b(r):=b(\max\{r,a\})$ (bounded and Lipschitz on
$\mathbb R$), $\bar R$ the solution of $d\bar R=\bar b(\bar R)dt+\sqrt2d\beta$, $\bar R_0=x$; it coincides with $R$ up to $\tau_a$. Under
the law $Q$ of $\omega=x+\sqrt2\beta$ on $C([0,T_*])$, Girsanov's theorem and optional stopping give
$\mathbb P_x(\tau_a\in A)=E_Q[\Lambda_{\tau_a};\tau_a\in A]$ for $A\subset(0,T_*]$, and Itô's formula for $\bar\Phi(r):=\frac12\int_a^r\bar b$
($C^1$ with Lipschitz derivative; $\bar\Phi=\frac12\log(m/m(a))$ on $[a,\infty)$) gives
$\Lambda_{\tau_a}=(m(a)/m(x))^{1/2}\exp(-\int_0^{\tau_a}V(\omega_v)dv)$, since $\omega\ge a>r_1$ on $[0,\tau_a]$ and $\omega$ spends zero
Lebesgue time at $1$. Then $V\ge-(\gamma/2+1)$, and the $Q$-density of $\tau_a$ is $d(4\pi t^3)^{-1/2}e^{-d^2/(4t)}$. ∎

(The paper's Lemma lem:Ha states this for $a\le a_K$, but its proof uses only $V\ge-(\gamma/2+1)$ on $(a,\infty)$.)

**Lemma 3.3 (a uniform bound at the lag $\ell=16\gamma^{-2}$).** Let $\gamma\ge100$, $a\ge r_1$ and $\ell:=16\gamma^{-2}$. Then
$$\sup_{x>a}\ \sup_{s\in[\ell,2\ell]}\Psi^a_x(s)\ \le\ \bar M:=e^{(\gamma+2)\ell}\,\frac{\gamma^2}{32\sqrt\pi}\,(1+\sqrt5)\,e^{\frac{1+\sqrt5}2-\frac{3+\sqrt5}4}\ \le\ 0.0915\,\gamma^2 .$$

*Proof.* On $[r_1,\infty)$, $-b\le\gamma/4$: on $(r_1,1)$, $-b(r)<\gamma(r^2-r_1^2)/(2r)\le\gamma/4$ because $(r^2-r_1^2)/(2r)$ increases
to $\frac14$ at $r=1$; on $[1,\infty)$, $-b=(\gamma/4-1)/r<\gamma/4$. Since $(\log m)'=b$, $(m(a)/m(x))^{1/2}=\exp(-\frac12\int_a^xb)
\le e^{\gamma d/8}$. For $s\in[\ell,2\ell]$: $e^{(\gamma/2+1)s}\le e^{(\gamma+2)\ell}$, $s^{-3/2}\le\ell^{-3/2}$ and
$e^{-d^2/(4s)}\le e^{-d^2/(8\ell)}$. With $d=w\sqrt\ell=4w/\gamma$ we get $\gamma d/8=w/2$, $d^2/(8\ell)=w^2/8$,
$d\,\ell^{-3/2}=w\gamma^2/16$, so $\Psi^a_x(s)\le e^{(\gamma+2)\ell}\frac{\gamma^2}{32\sqrt\pi}\,we^{w/2-w^2/8}$, and
$\max_{w>0}we^{w/2-w^2/8}$ is attained at $w^2-2w-4=0$, $w=1+\sqrt5$, with value $4.4079$. Finally
$e^{(\gamma+2)\ell}\le e^{0.1632}$ for $\gamma\ge100$, and $4.4079\,e^{0.1632}/(32\sqrt\pi)=0.09149$. ∎

[numerical: the exact supremum is $0.0383\gamma^2$ at $\gamma=100$ and $0.0353\gamma^2$ for large $\gamma$; `code_C/iii_constants.py`.]

**Lemma 3.4 (tail of $\tau_a$ from inside the annulus).** Let $\gamma\ge100$, $a\in[a_1,1)$, $r_0\in(a,1]$,
$v_*:=\kappa\gamma^{-1/2}-\sqrt2=(1+r_1)\gamma^{1/2}/2-\sqrt2$ and $R_*:=(\gamma/4-1)/v_*$. Then $R_*>1$ and, for every $t>0$ with
$v_*t>1-a$,
$$\mathbb P_{r_0}(\tau_a>t)\ \le\ \frac{(1-a)\,v_*}{e^{\gamma/4-1-v_*}-1}+\frac12\exp\Big(-\frac{(v_*t-(1-a))^2}{4t}\Big).$$

*Proof.* (1) *Drift.* For $r\in[a,1]$, $b(r)\le\sqrt2-\kappa(r-r_1)\le\sqrt2-\kappa(a_1-r_1)=-v_*$; for $r\in[1,R_*]$,
$b(r)=-(\gamma/4-1)/r\le-v_*$. So $b\le-v_*<0$ on $[a,R_*]$; and $R_*>1$ because $\gamma/4-1-v_*=\gamma/4-0.8536\gamma^{1/2}+0.414>0$.

(2) *Exit through the top.* $R$ is a regular diffusion with scale $s$, so $\mathbb P_{r_0}(\tau_{R_*}<\tau_a)=(s(r_0)-s(a))/(s(R_*)-s(a))$
[RY, VII.3.2]. By (1), $m$ is decreasing on $[a,R_*]$ and $m(r_0)/m(r)=\exp(-\int_{r_0}^rb)\ge e^{v_*(r-r_0)}$ for $r\in[r_0,R_*]$.
So $s(r_0)-s(a)\le(r_0-a)/m(r_0)$ and $s(R_*)-s(a)\ge\int_{r_0}^{R_*}dr/m(r)\ge(e^{v_*(R_*-r_0)}-1)/(v_*m(r_0))$. Hence
$\mathbb P_{r_0}(\tau_{R_*}<\tau_a)\le(r_0-a)v_*/(e^{v_*(R_*-r_0)}-1)$, and $r_0\le1$, $v_*(R_*-1)=\gamma/4-1-v_*$.

(3) *Pathwise comparison.* Let $\tilde R_t:=r_0-v_*t+\sqrt2\beta_t$ with the Brownian motion $\beta$ of $R$
($R_t=r_0+\int_0^tb(R_u)du+\sqrt2\beta_t$). For $t\le\zeta:=\tau_a\wedge\tau_{R_*}$, $R_t-\tilde R_t=\int_0^t(b(R_u)+v_*)du\le0$ by (1).
If $\tau_a>t$ and $\tau_{R_*}>\tau_a$, then $\zeta=\tau_a>t$, so $\tilde R\ge R>a$ on $[0,t]$; in particular $\tilde R_t>a$. Thus
$\{\tau_a>t\}\subset\{\tau_{R_*}<\tau_a\}\cup\{\sqrt2\beta_t>v_*t-(r_0-a)\}$, and Lemma lem:BM(a) bounds the last probability by
$\frac12e^{-(v_*t-(1-a))^2/(4t)}$. ∎

**Proposition 3.1 (item (iii)).** Let $\gamma\ge100$, $a\in[a_1,1)$ and $r_0\in(a,1]$. Then the law of $\tau_a$ under $\mathbb P_{r_0}$,
restricted to $[\frac14,\infty)$, has a density at most
$$\varepsilon(\gamma):=\bar M\Big[\frac{0.2929\,v_*}{e^{\gamma/4-1-v_*}-1}+\frac12e^{-(0.248v_*-0.2929)^2/0.992}\Big]\ \le\ 51.4 .$$
Moreover $\varepsilon$ decreases on $[100,\infty)$, with $\varepsilon(200)\le6.5$, $\varepsilon(400)\le0.015$ and
$\varepsilon(1000)\le4\cdot10^{-12}$. In particular Conjecture conj:L(iii) holds, with $C\gamma^{1/2}$ replaced by the absolute
constant $51.4$, for all $a\ge a_1$ (which includes all $a\ge a_2$).

*Proof.* Let $t\ge\frac14$ and $A\subset[t,t+\ell]$ Borel, $\ell=16\gamma^{-2}\le0.0016$. On $\{\tau_a\in A\}$ we have $\tau_a>t-\ell$.
By the Markov property at $t-\ell$ and Lemma 3.2 (applied at the point $R_{t-\ell}>a$),
$$\mathbb P_{r_0}(\tau_a\in A)=\mathbb E_{r_0}\big[\mathbb P_{R_{t-\ell}}(\tau_a\in A-(t-\ell));\ \tau_a>t-\ell\big]\le\bar M\,|A|\,\mathbb P_{r_0}(\tau_a>t-\ell),$$
because $A-(t-\ell)\subset[\ell,2\ell]$ and Lemma 3.3 bounds $\Psi^a_z$ there for every $z>a$. A Borel $A\subset[\frac14,\infty)$ is a
disjoint union of such pieces, and $\mathbb P_{r_0}(\tau_a>t-\ell)\le\mathbb P_{r_0}(\tau_a>0.248)$ for $t\ge\frac14$. Lemma 3.4 with
$t=0.248$ applies, since $0.248v_*\ge0.248\cdot7.12>0.2929\ge1-a$, and gives $\varepsilon(\gamma)$, because both terms of
Lemma 3.4 increase with $1-a$ and $1-a\le1-r_1\le0.2929$. Monotonicity: with $u=\gamma^{1/2}\ge10$, $\log(\gamma^2e^{-(0.248v_*-0.2929)^2/0.992})$
has $u$-derivative $4/u-0.4268(0.2117u-0.6436)<0$ at $u=10$ and decreasing in $u$; $\gamma^2v_*/(e^{\gamma/4-1-v_*}-1)$ decreases
because $\frac{d}{d\gamma}(\gamma/4-1-v_*)\ge0.207$ while $\frac{d}{d\gamma}\log(\gamma^2v_*)\le\frac2\gamma+\frac{0.4268\gamma^{-1/2}}{v_*}\le0.026$
for $\gamma\ge100$; and
$e^{(\gamma+2)\ell}$ decreases. The numerical values are from `code_C/iii_constants.py` (output `iii_constants_out.txt`):
$\varepsilon(100)=51.31$, $\varepsilon(200)=6.44$, $\varepsilon(400)=0.0148$, $\varepsilon(1000)=3.7\cdot10^{-12}$. ∎

**Remarks.** (a) The constant $51.4$ is driven by $\gamma=100$, where the drift at $a_1$ is only $v_*\approx7.1$; for $a\ge a_2$ and
$\gamma\ge400$ the same proof (with $v_*$ replaced by $(1+r_1)\gamma^{1/2}-\sqrt2$) gives far smaller values. (b) As predicted in the
paper (after Conjecture conj:L), the density is exponentially small for large $\gamma$; the order $\gamma^2$ of $\bar M$ is harmless.
(c) The proof does not use Lemma lem:E: the Markov bound $\mathbb P(\tau_a>1/8)\le 8\mathbb E\tau_a\lesssim\log\gamma/\gamma$ would
lose against $\bar M\asymp\gamma^2$, so the exponential tail of Lemma 3.4 is essential.

## 4. A universal on-diagonal bound, and first passage at levels $a\ge a_1$  [proved]

**Theorem 4.1 (universal on-diagonal bound).** For every $\gamma>0$, every $x>0$ and every $u>0$,
$$D_u(x,x)=e^{H(x)}q_u(x,x)\le\frac8{x^2}+\frac4{x\sqrt u}.$$

*Proof.* The proof of Theorem thm:F with $H(0)$ replaced by $H(x)$. $H$ is nonincreasing on $(0,\infty)$ ($H'=0$ on $(0,r_1)$,
$H'(r)=-\gamma(r^2-r_1^2)/(2r)$ on $(r_1,1)$, $H'(r)=-\gamma/(4r)$ on $(1,\infty)$). Hence for $0<y\le x$: $m(y)=ye^{H(y)}\ge ye^{H(x)}$
and $s(x)-s(y)\le e^{-H(x)}\log(x/y)$. Let $\lambda>0$ and $\theta:=e^{-H(x)}\lambda$; the set $B$ of Lemma lem:oneball contains
$(xe^{-\lambda},x]$, so $m(B)\ge e^{H(x)}\frac{x^2}2(1-e^{-2\lambda})$. Lemma lem:oneball (valid for every $x>0$) with $2t=u$ gives
$e^{H(x)}q_u(x,x)\le\max\{8/(x^2(1-e^{-2\lambda})),\,4\lambda/u\}\le\max\{8/x^2+4/(x^2\lambda),\,4\lambda/u\}$, and $\lambda=\sqrt u/x$. ∎

So Theorem thm:F holds at every radius, uniformly in $\gamma$, in the normalisation $D_u(x,x)$ (the density at $|y|=x$ of $X_u$
started uniformly on $\{|y|=x\}$, times $2\pi$). Theorem thm:Kprime is the special case $x\le a_K$, via $H(0)-H(x)\le K^2/2$.
[numerical: `code_C/check_Fprime.py`, output `check_Fprime_out.txt`: for $\gamma\in\{10^2,10^3,10^4\}$, $x$ from $0.6$ to $1.5$ and
$u\in[10^{-3},10]$ the computed $D_u(x,x)$ is at most $0.217$ times the bound; at small $u$ deep in the annulus it matches
$(x\sqrt{4\pi u})^{-1}e^{-Vu}$, e.g. ratio $0.26$ at $\gamma=10^3$, $x=0.8$, $u=10^{-3}$, where $e^{-Vu}\approx e^{-1.4}$.]

**Corollary 4.2 (off-diagonal).** For $0<y\le z$ and $v>0$: $e^{H(y)}q_v(z,y)\le\big(e^{H(y)-H(z)}D_v(z,z)D_v(y,y)\big)^{1/2}$, and
$e^{H(z)}q_v(z,y)\le\frac zy\big(\frac8{z^2}+\frac4{z\sqrt v}\big)$.

*Proof.* $q_v(z,y)^2\le q_v(z,z)q_v(y,y)$ (Remark rem:kernel(c)). The first claim is this inequality multiplied by $e^{2H(y)}$. For the
second, multiply by $e^{2H(z)}$ and use $e^{H(z)}\le e^{H(y)}$: $e^{H(z)}q_v(z,y)\le(D_v(z,z)D_v(y,y))^{1/2}$, and by Theorem 4.1
$D_v(y,y)\le(z/y)^2(8/z^2+4/(z\sqrt v))$ because $z/y\ge1$. ∎

**Lemma 4.3 (first passage at the target).** For $0<a<r_0$ and $t>0$,
$$D_t(r_0,a)\le\frac8{a^2}\,\mathbb P_{r_0}(\tau_a<t)+\frac4a\,\mathbb E_{r_0}\big[(t-\tau_a)^{-1/2};\ \tau_a<t\big].$$

*Proof.* By eq:firstpassage, for $m$-a.e. $y\in(a/2,a)$, $e^{H(a)}q_t(r_0,y)=\mathbb E_{r_0}[e^{H(a)}q_{t-\tau_a}(a,y);\tau_a<t]$, and
Corollary 4.2 ($z=a$) bounds this by $\frac ay$ times the right side. Let $y\uparrow a$ along such points; $q_t(r_0,\cdot)$ is continuous
by (D1). ∎

**Lemma 4.4 (bathtub).** Let $t\ge1$ and let $\tau\ge0$ be a random time whose law, restricted to $[t-\frac12,t)$, has a density at most
$A\ge2$. Then $\mathbb E[(t-\tau)^{-1/2};\tau<t]\le\sqrt2+2\sqrt A$.

*Proof.* On $\{\tau<t-\frac12\}$ the integrand is at most $\sqrt2$. On $[t-\frac12,t)$ the integral of the decreasing function
$(t-s)^{-1/2}$ against a measure with density at most $A$ and mass at most $1$ is largest when the density equals $A$ on
$[t-1/A,t)$, which gives $\int_0^{1/A}Aw^{-1/2}dw=2\sqrt A$. ∎

**Lemma 4.5 (density of $\tau_a$ at levels $a\ge a_1$).** Let $\gamma\ge100$, $a\ge a_1$ and $r_0>a$. Then the law of $\tau_a$ under
$\mathbb P_{r_0}$, restricted to $[\frac12,\infty)$, has a density at most
$$A(\gamma):=4C_F\gamma^{1/2}+\varepsilon(\gamma)\ \le\ 7.76\,\gamma^{1/2}\qquad(\to4e^{-1/2}\gamma^{1/2}(1+o(1))=2.43\gamma^{1/2}(1+o(1))).$$

*Proof.* Case $a<1$, $r_0\le1$: Proposition 3.1 (density $\le\varepsilon(\gamma)$ on $[\frac14,\infty)$).
Case $a\ge1$: by Remark 2.3(b) (scaling) the density is at most $C_F\gamma^{1/2}/s\le2C_F\gamma^{1/2}$ for $s\ge\frac12$.
Case $a<1<r_0$: paths from $r_0$ pass $1$ before $a$, so $\tau_a=\tau_1+\sigma$ with $\sigma:=\tau_a\circ\theta_{\tau_1}$ ($\tau_1<\infty$
a.s. since $s(0+)=-\infty$, $s(\infty)=\infty$). By the strong Markov property $\sigma$ is independent of $\tau_1$ with law
$\mathbb P_1(\tau_a\in\cdot)$. For Borel $B\subset[\frac12,\infty)$:
on $\{\tau_1+\sigma\in B,\ \tau_1\ge\sigma\}$ we have $\tau_1\ge\frac14$, and conditioning on $\sigma$, Remark 2.3(a) (density of $\tau_1$
at most $C_F\gamma^{1/2}/s\le4C_F\gamma^{1/2}$ on $[\frac14,\infty)$) bounds its probability by $4C_F\gamma^{1/2}|B|$; on
$\{\tau_1+\sigma\in B,\ \sigma>\tau_1\}$ we have $\sigma>\frac14$, and conditioning on $\tau_1$, Proposition 3.1 with $r_0=1$ bounds its
probability by $\varepsilon(\gamma)|B|$. Numerically $4C_F\le2.62$ and $\varepsilon(\gamma)\le51.4\le5.14\gamma^{1/2}$ for $\gamma\ge100$. ∎

## 5. The global radial bound: $\sup_{t\ge1}\|P_t\|^{\rm rad}_{1\to\infty}\asymp\gamma^{1/4}$  [proved]

**Theorem 5.1.** Let $\gamma\ge100$ and $t\ge1$. For all $r_0,r>0$,
$$D_t(r_0,r)\le\max\big\{640\pi,\ 66.9+60.9\,\gamma^{1/4}\big\}.$$
Consequently, for every radial probability density $\rho_0$ on $\mathbb R^2$ and every $x\ne0$ (version eq:radial of $P_t\rho_0$),
$$P_t\rho_0(x)\le\max\{320,\ 10.7+9.7\,\gamma^{1/4}\},\qquad\text{i.e.}\qquad\sup_{t\ge1}\|P_t\|^{\rm rad}_{1\to\infty}\le\max\{320,\ 10.7+9.7\gamma^{1/4}\}.$$
Together with Corollary cor:B(a), for $\gamma\ge10^8$:
$\ 4.9\cdot10^{-3}\gamma^{1/4}\le\sup_{t\ge1}\|P_t\|^{\rm rad}_{1\to\infty}\le10.7+9.7\gamma^{1/4}$: the exact order is $\gamma^{1/4}$.

*Proof.* Put $A:=A(\gamma)\le7.76\gamma^{1/2}$ (Lemma 4.5), so $2\sqrt A\le5.572\gamma^{1/4}$. Recall $a_1=r_1+\gamma^{-1/2}$ and
$H(0)-H(a_1)\le\int_{r_1}^{a_1}\gamma(w-r_1)dw=\frac12$ (by $|H'(w)|\le\gamma(w-r_1)$ for $w\ge r_1$, proof of Theorem thm:Kprime).

(α) *Targets $r\le r_1/2$.* $D_t(r_0,r)\le640\pi$ for every $r_0>0$: first step of the proof of Theorem thm:G (Proposition prop:C with
$\delta=r_1/2$, Lemma lem:radial, continuity).

(β) *Reduction.* If $r\ge r_1/2$ and $r_0<r$, then $D_t(r_0,r)\le D_t(r,r_0)$ by eq:inward, which is a case with start $\ge$ target.
So let $r_0\ge r\ge r_1/2$.

(γ) *$r_0=r$.* Theorem 4.1: $D_t(r,r)\le8/r^2+4/(r\sqrt t)\le64+8\sqrt2\le75.4$.

(δ) *$r\ge a_1$, $r_0>r$.* Lemma 4.3 with $a=r$, Lemma 4.4 (applicable by Lemma 4.5, as $[t-\frac12,t)\subset[\frac12,\infty)$),
$8/r^2\le16$ and $4/r\le4\sqrt2$: $D_t(r_0,r)\le16+4\sqrt2(\sqrt2+2\sqrt A)\le24+31.6\gamma^{1/4}$.

(ε) *$r_1/2\le r<a_1$, $r<r_0\le a_1$.* By Corollary 4.2 and Theorem 4.1 at $r_0$ and $r$ (both $\ge r_1/2$), and
$H(r)-H(r_0)\le H(0)-H(a_1)\le\frac12$: $D_t(r_0,r)\le e^{1/4}(64+8\sqrt2)\le96.8$.

(ζ) *$r_1/2\le r<a_1<r_0$.* For $y\in[r_1/2,a_1)$ and $v>0$, Corollary 4.2 with $z=a_1$, $H(y)-H(a_1)\le\frac12$, and Theorem 4.1 at
$a_1$ ($\ge r_1$) and $y$ ($\ge r_1/2$) give, with $\alpha=v^{-1/2}$,
$e^{H(y)}q_v(a_1,y)\le e^{1/4}((16+4\sqrt2\alpha)(64+8\sqrt2\alpha))^{1/2}\le e^{1/4}(40+8.5\alpha)$ (compare coefficients after squaring:
$1024\le1600$, $543.1\le680$, $64\le72.25$). By eq:firstpassage at level $a_1$, for $m$-a.e. $y\in[r_1/2,a_1)$,
$$e^{H(y)}q_t(r_0,y)=\mathbb E_{r_0}\big[e^{H(y)}q_{t-\tau_{a_1}}(a_1,y);\tau_{a_1}<t\big]\le e^{1/4}\big(40+8.5\,\mathbb E_{r_0}[(t-\tau_{a_1})^{-1/2};\tau_{a_1}<t]\big),$$
and by continuity (D1) this holds for every $y\in[r_1/2,a_1]$, in particular $y=r$. Lemmas 4.4 and 4.5 (level $a_1$) give
$D_t(r_0,r)\le e^{1/4}(40+8.5\sqrt2+8.5\cdot5.572\gamma^{1/4})\le66.9+60.9\gamma^{1/4}$.

The maximum of the bounds in (α)–(ζ) is $\max\{640\pi,66.9+60.9\gamma^{1/4}\}$. Divide by $2\pi$ and use Lemma lem:radial. ∎

**Remarks 5.2.** (a) *What is used.* From the paper: Lemma lem:radial, (D1)–(D2), eq:inward, eq:firstpassage, Lemmas lem:resistance
and lem:oneball (verified with Theorem thm:F), Proposition prop:C (verified), eq:Hprime, eq:b2, Step 2 of Lemma lem:H (re-derived as
Lemma 3.2), Lemma lem:BM(a) (a Gaussian tail bound), and the identification $\tau_1=T_{1/2}$ (BESQ$^{2-2\mu}$, $Y=R^2/2$ by Itô) from the
proof of Lemma lem:W. **Not used:** Lemma lem:H(b),(c), Lemma lem:E, the bound of Lemma lem:W, Propositions prop:A and prop:Aa, Theorems
thm:Kprime and thm:layer, Lemma lem:transit, and Conjecture conj:L(ii). In particular the result does not rest on any hostile-only item.
(b) *Comparison.* On the plateau this improves Theorem thm:G ($320+34\gamma^{1/4}$) and is of the same form as the blind
reconstruction's $\max\{320,5.1+7.0\gamma^{1/4}\}$; on the boundary layer it removes the factors $e^{K^2}$ of Theorem thm:layer;
outside the layer it is new. Asymptotically ($C_F\to e^{-1/2}$, $\varepsilon\to0$) the bound is $(5.5+o(1))\gamma^{1/4}$.
(c) *Why item (ii) is not needed.* Remark rem:conditional splits $D_{t-\tau_a}(a,a)$ into transit and return parts because it uses
the kernel at the target. Lemma 4.3 only needs the on-diagonal bound $D_v(a,a)\lesssim1+v^{-1/2}$, which Theorem 4.1 gives at every
radius; the transit kernel's concentration (Lemma lem:transit) is then irrelevant, since the time integral is controlled by the
density of $\tau_a$ alone.
(d) The proof gives no decay in $t$, like Theorem thm:G (Remark rem:plateau(b)).

## 6. Item (ii) of Conjecture conj:L

Notation: $a>r_1$, $a'=(r_1+a)/2$, $e':=a'-r_1=(a-r_1)/2$, $\tau':=\tau_{a'}$, $D^{\rm tr}_u=e^{H(a)}q^{(a')}_u(a,a)$,
$D^{\rm ret}_u:=D_u(a,a)-D^{\rm tr}_u$, $\Delta_a:=H(0)-H(a)$, $\delta_a:=H(a')-H(a)$, $E_a(u):=\mathbb E_a[(u-\tau')^{-1/2};\tau'<u]$.

**6.1 Weak form (ii′)** [proved]. $0\le D^{\rm ret}_u\le D_u(a,a)\le16+4\sqrt2u^{-1/2}$ for all $a\ge r_1$, $u,\gamma>0$ (Theorem 4.1).
This is all that Remark rem:conditional uses from (ii) ("the rest is $O(1+\mathbb E[(t-\tau_a)^{-1/2}])$"). So the sketch of Remark
rem:conditional now runs without conjectures, given its other ingredients (Lemma lem:transit, Theorem thm:layer, both audit-only).
Theorem 5.1 is a shorter route that needs neither of them.

**6.2 The return identity** [proved]. For $a>r_1$ and $u>0$:
$$D^{\rm ret}_u\le e^{-\delta_a/2}\big(16+4\sqrt2\,E_a(u)\big).$$
*Proof.* Strong Markov at $\tau'$ and Tonelli: for $m$-a.e. $y>a'$,
$q_u(a,y)=q^{(a')}_u(a,y)+\mathbb E_a[q_{u-\tau'}(a',y);\tau'<u]$. For $y\in(a',a]$ and $w>0$, by Cauchy–Schwarz and Theorem 4.1 at
$a'$ and $y$ (both $\ge r_1$), $e^{H(a)}q_w(a',y)\le(e^{H(a)-H(a')}D_w(a',a')\,e^{H(a)-H(y)}D_w(y,y))^{1/2}\le e^{-\delta_a/2}(16+4\sqrt2w^{-1/2})$.
Multiply by $e^{H(a)}$ and let $y\uparrow a$; $q_u(a,\cdot)$ and $q^{(a')}_u(a,\cdot)$ are continuous on $(a',\infty)$ [IM, §4.11]. ∎

**6.3 Theorem (Conjecture conj:L(ii) for $a_2\le a\le1$)** [proved]. Let $\gamma\ge100$ and $a\in[a_2,1]$. Then for all $u>0$
$$D_u(a,a)-D^{\rm tr}_u\le98\,e^{-\delta_a/4}(1+u^{-1/2})\le98\,e^{-0.16\,(H(0)-H(a))}(1+u^{-1/2}).$$

*Proof.* (0) *Exponents.* On $[r_1,1]$, $\kappa(w-r_1)\le|H'(w)|\le\gamma(w-r_1)$. Hence $\delta_a\ge\frac\kappa2((2e')^2-e'^2)=1.2803\gamma e'^2$ and
$\Delta_a\le\frac\gamma2(a-r_1)^2=2\gamma e'^2$, so $\delta_a\ge0.640\Delta_a$. Also $X:=\gamma^{1/2}e'\ge1$ because $a\ge a_2$, and
$a'\in[a_1,\frac{1+r_1}2]$.

(1) *Bathtub at $u/2$.* As in Lemma 4.4, $E_a(u)\le\sqrt{2/u}+2\sqrt{F(u)}$ with $F(u):=\operatorname{ess\,sup}_{s\in[u/2,u]}f(s)$,
where $f$ is the density of $\tau'$ under $\mathbb P_a$ (it exists by Lemma 3.2).

(2) *Small times, $u\le1/\gamma$.* Lemma 3.2 at level $a'$ from $x=a$ ($d=e'$, $(m(a')/m(a))^{1/2}\le e^{\delta_a/2}$) and
$\max_zze^{-z^2/4}=\sqrt2e^{-1/2}$ give $f(s)\le e^{\delta_a/2}e^{(\gamma/2+1)s}\cdot0.2420/s\le0.403e^{\delta_a/2}/s$ for $s\le1/\gamma$. So
$F(u)\le0.806e^{\delta_a/2}/u$, and by 6.2,
$D^{\rm ret}_u\le e^{-\delta_a/2}(16+8u^{-1/2})+8\sqrt2\cdot0.898\,e^{-\delta_a/4}u^{-1/2}\le e^{-\delta_a/4}(16+18.2u^{-1/2})$.

(3) *A lag bound.* Let $\ell:=1/(4\gamma)$ and $\bar M':=\sup_{x>a'}\sup_{v\in[\ell,2\ell]}\Psi^{a'}_x(v)$. Then
$\bar M'\le2.912\,\gamma\,(X+1.47)\,e^{X^2/4}$. Indeed, for $v\in[\ell,2\ell]$: $e^{(\gamma/2+1)v}\le e^{0.255}$,
$(2\sqrt\pi v^{3/2})^{-1}\le8\gamma^{3/2}/(2\sqrt\pi)$, $e^{-d^2/4v}\le e^{-\gamma d^2/2}$ ($d=x-a'$). If $x\le1$:
$-\frac12\int_{a'}^xb\le\frac\gamma4((x-r_1)^2-e'^2)$ (as $-b\le|H'|\le\gamma(w-r_1)$), and the total exponent is
$\frac\gamma4e'^2-\frac\gamma4(d-e')^2$, so $d\,e^{(\cdot)}\le e^{X^2/4}(e'+\sqrt{2/(e\gamma)})$. If $x>1$: with $p=1-a'\ge0.146>\frac18$,
$q=x-1$, $-\frac12\int_{a'}^xb\le\frac\gamma4((1-r_1)^2-e'^2)+\frac\gamma8q$, and the exponent is at most
$\frac\gamma4e'^2-\frac\gamma4(p-e')^2-\frac\gamma2q^2$; so $d\,e^{(\cdot)}\le e^{X^2/4}(e'+0.858\gamma^{-1/2}+(e\gamma)^{-1/2})$. Multiply:
$e^{0.255}\cdot8/(2\sqrt\pi)=2.912$.
By the Markov property at $t-\ell$ (as in the proof of Proposition 3.1), the density of $\tau'$ on $[t,t+\ell]$ is at most
$\bar M'\,\mathbb P_a(\tau'>t-\ell)$ for $t\ge\ell$. Hence $F(u)\le\bar M'\,\mathbb P_a(\tau'>u/2-\ell)$ for $u\ge1/\gamma$.

(4) *Tail.* Lemma 3.4 holds verbatim at level $a'$, start $r_0=a$, with $v_*$ replaced by $v':=\kappa e'-\sqrt2\ge0.834\kappa e'$
($\kappa e'\ge0.8536\gamma^{1/2}\ge8.53$), because $b\le-v'$ on $[a',(\gamma/4-1)/v']$ and $\gamma/4-1-v'\ge0.125\gamma$ (as
$\kappa e'\le\kappa\frac{1-r_1}2\le0.125\gamma$). With $c:=\kappa t$, $v't-e'\ge e'(0.834c-1)$, and $\kappa e'^2\ge0.8536$:
$\mathbb P_a(\tau'>t)\le\frac{0.0183\gamma}{e^{0.125\gamma}-1}+0.714\,e^{-0.1485c}$ for $c\ge1.2$.
For $u\in[8/\gamma,\frac12]$, $t:=u/2-\ell\ge\frac7{16}u$, so $c\ge0.3734\gamma u\ge2.98$, and
$\gamma u\,\mathbb P_a(\tau'>t)\le\frac{0.0092\gamma^2}{e^{0.125\gamma}-1}+0.714\sup_xxe^{-0.0555x}\le4.75$. For $u\in[1/\gamma,8/\gamma]$
trivially $\gamma u\,\mathbb P\le8$. So for $u\in[1/\gamma,\frac12]$: $F(u)\le23.3(X+1.47)e^{X^2/4}/u$, and by 6.2 and (1),
$D^{\rm ret}_u\le e^{-\delta_a/2}(16+8u^{-1/2})+54.6\sqrt{X+1.47}\,e^{X^2/8-\delta_a/2}u^{-1/2}$. Since $\delta_a\ge1.2803X^2$,
$\sqrt{X+1.47}\,e^{X^2/8-\delta_a/4}\le\sqrt{X+1.47}\,e^{-0.195X^2}\le1.293$ for $X\ge1$. So
$D^{\rm ret}_u\le e^{-\delta_a/4}(16+78.6u^{-1/2})$.

(5) *Large times, $u\ge\frac12$.* Proposition 3.1 at level $a'\in[a_1,1)$ with $r_0=a$: $F(u)\le\varepsilon(\gamma)\le51.4$. So
$D^{\rm ret}_u\le e^{-\delta_a/2}(16+8u^{-1/2}+8\sqrt2\sqrt{51.4})\le e^{-\delta_a/2}(97.2+8u^{-1/2})$.

Combining (2), (4), (5): $D^{\rm ret}_u\le e^{-\delta_a/4}(97.2+78.6u^{-1/2})$, and $\delta_a/4\ge0.16\Delta_a$ by (0). ∎

**6.4 Conjecture conj:L(ii) fails as stated for large $a$** [numerical + heuristic; not proved]. For $a\ge2-r_1$ (so $a'\ge1$),
$\delta_a=\frac\gamma4\log\frac{2a}{a+r_1}<\frac\gamma4\log2$ stays bounded while $\Delta_a=\frac\gamma8(1-\log2)+\frac\gamma4\log a\to\infty$. The
return part is of size $e^{-\Theta(\delta_a)}$, not $e^{-\Theta(\Delta_a)}$: a particle at $a'\approx a/2$ climbs back to $a$
before going down to $a/4$ with probability $\frac{s(a/2)-s(a/4)}{s(a)-s(a/4)}\approx2^{-\gamma/4}$ for every $a$, and then contributes
$\gtrsim a^{-2}$ (polynomially in $\gamma$) to $D_u(a,a)$ at times $u\asymp a^2/\gamma$. Against $e^{-c\Delta_a}\asymp a^{-c\gamma/4}$ this
violates (ii) for $a\to\infty$ as soon as $c\gamma/4>2$; since $c$ must not depend on $\gamma\ge100$, (ii) cannot hold with absolute
$c>0$ on all of $a\ge a_2$.
Numerics (`code_C/check_ii.py`, output `check_ii_out.txt`; chain discretisation, killed chain for $D^{\rm tr}$), $\gamma=100$:
$S(a):=\sup_u D^{\rm ret}_u/(1+u^{-1/2})$ gives

| $a$ | $1.0$ | $1.25$ | $1.5$ | $2$ | $3$ | $4$ |
|---|---|---|---|---|---|---|
| $\Delta_a$ | 3.84 | 9.41 | 13.97 | 21.16 | 31.30 | 38.49 |
| $\delta_a$ | 2.83 | 6.10 | 7.67 | 9.76 | 12.04 | 13.26 |
| $-\log S/\Delta_a$ | 0.80 | 0.79 | 0.68 | 0.56 | 0.47 | 0.42 |
| $-\log S/\delta_a$ | 1.09 | 1.22 | 1.23 | 1.22 | 1.22 | 1.23 |

So the effective exponent with respect to $\Delta_a$ decays, while with respect to $\delta_a$ it is constant ($\approx1.22$). (For
$\gamma=400$ the values for $a\ge1.5$ are below the double-precision floor $\sim10^{-14}$ and are not resolved.)
**Corrected form:** (ii*) $D^{\rm ret}_u\le Ce^{-c\,\delta_a}(1+u^{-1/2})$ for $a\ge a_2$. Theorem 6.3 proves (ii*) for $a\in[a_2,1]$
(where it is equivalent to (ii)).

**6.5 Proposition ((ii*) for $a\ge2-r_1$)** [proved]. Let $\gamma\ge100$ and $a\ge2-r_1$ (so $a'\ge1$). Then
$D^{\rm ret}_u\le16.3\,e^{-\delta_a/4}(1+u^{-1/2})$ for all $u>0$, and $\delta_a=\frac\gamma4\log\frac{2a}{a+r_1}\ge\frac\gamma4\log(2-r_1)\ge0.064\gamma$.

*Proof.* The passage $a\to a'$ stays in $[1,\infty)$, so by Remark 2.3 (Theorem 2.2 and scaling) the density of $\tau_{a'}$ under
$\mathbb P_a$ is at most $C_F\gamma^{1/2}/s$ for all $s>0$. Hence $F(u)\le2C_F\gamma^{1/2}/u$ and, by step (1) of 6.3,
$E_a(u)\le(\sqrt2+2\sqrt{2C_F}\gamma^{1/4})u^{-1/2}$. By 6.2,
$D^{\rm ret}_u\le e^{-\delta_a/2}(16+(8+16\sqrt{C_F}\gamma^{1/4})u^{-1/2})$, with $16\sqrt{C_F}\le12.95$, and
$\gamma^{1/4}e^{-\delta_a/4}\le\gamma^{1/4}e^{-0.016\gamma}\le0.64$ for $\gamma\ge100$. ∎

**Open range $1<a<2-r_1$** (there $a'<1<a$ and $\delta_a\ge0.027\gamma$). 6.2 and steps (1), (2) of 6.3 go through unchanged
(Lemma 3.2 from $x=a$, with $(m(a')/m(a))^{1/2}\le e^{\delta_a/2}$). Splitting $\tau_{a'}=\tau_1+\sigma$ as in Lemma 4.5, the $\tau_1$ part
has density $\le C_F\gamma^{1/2}/s$, which suffices as in 6.5. **Smallest missing lemma:**
$$\text{(M)}\qquad\text{for }a'\in(\tfrac{1+r_1}2,1),\ \text{the density of }\tau_{a'}\text{ under }\mathbb P_1\text{ satisfies }f(s)\le C\,e^{\theta\delta_a}(1+s^{-1})
\ (s>0)\ \text{with absolute }C\text{ and }\theta<1 .$$
For $s\le1/\gamma$ this is step (2) ($\theta=\frac12$), and for $s\ge\frac14$ it is Proposition 3.1 ($\theta=0$). For
$1/\gamma\le s\le\frac14$, steps (3)–(4) of 6.3 apply with start $1$ in place of $a$ and give $f(s)\lesssim\gamma(X+1.47)e^{X^2/4}\,\mathbb P_1(\tau_{a'}>s/2)$,
with $X=\gamma^{1/2}(a'-r_1)$. The exponent bookkeeping $X^2/4\le\theta\delta_a$ is what has not been checked: $X^2/4\le0.195\delta_a$ at
$a=1$, and $X^2/4\le0.34\delta_a$ at $a=2-r_1$, where $\delta_a\ge\frac\gamma4\log a$ takes over. The same applies to the tail
constant, since the drift at $a'$ now exceeds $v_*$. Evidence: $S(1.25)\approx e^{-1.22\delta_a}$ in the table above. Neither (ii) nor
(ii*) is needed for Theorem 5.1.

## Ledger (version 1; rows are added as sections are completed)

| id | claim | tag |
|---|---|---|
| C-mix | Poisson–Gamma mixture formula for $p_1$ (Lemma 1.1) | [proved] §1; [numerical] agreement to 28 digits |
| C-F2a | (F2a) for ALL $x,y>0$: $p_1\le(2\sqrt{2\pi\mu})^{-1}$, sharp (Prop. 1.2) | [proved] §1 |
| C-F2b | (F2b): $p_1\le(2\sqrt e)^{-1}y^{-1/2}$ for all $x,y>0$ (Prop. 1.4) | [proved] §1 |
| C-num-F2 | $\sqrt\mu\sup p_1\in[0.1981,0.19947]$ for $\mu=12.5$–$12500$; $\sup\sqrt y\,p_1\ge0.19947$ (the paper's "$\le0.1962$" is wrong, harmlessly) | [numerical] §1 |
| C-flux | flux bound $2\mu\le\Phi'(h)\le2\mu+(\pi h)^{-1/2}$ via Laplace transforms (Lemma 2.1) | [proved] §2 |
| C-F | **Conjecture conj:F** with $C_F=2(1+\sqrt{2/\pi}\gamma^{-1/2})/(2\sqrt e)\le0.655$, $\gamma\ge100$ (Thm. 2.2) | [proved] §2 |
| C-G | Girsanov bound at any level $a\ge r_1$ (Lemma 3.2) | [proved] §3 (Step 2 of Lemma lem:H verbatim) |
| C-Mbar | $\sup_{x>a,\,s\in[\ell,2\ell]}\Psi^a_x(s)\le0.0915\gamma^2$, $\ell=16\gamma^{-2}$ (Lemma 3.3) | [proved] §3 |
| C-tail | $\mathbb P_{r_0}(\tau_a>t)\le\frac{(1-a)v_*}{e^{\gamma/4-1-v_*}-1}+\frac12e^{-(v_*t-(1-a))^2/4t}$, $a\ge a_1$, $r_0\le1$ (Lemma 3.4) | [proved] §3 |
| C-iii | **Conjecture conj:L(iii)**, strong form: density of $\tau_a$ on $[\frac14,\infty)$ $\le\varepsilon(\gamma)\le51.4$ for $a\in[a_1,1)$, $r_0\in(a,1]$; $\varepsilon(400)\le0.015$ (Prop. 3.1) | [proved] §3; constants [numerical-evaluated explicit formula] |
| C-F′ | $D_u(x,x)\le8x^{-2}+4x^{-1}u^{-1/2}$ for ALL $x,u,\gamma>0$ (Thm. 4.1) | [proved] §4; [numerical] ratio $\le0.217$ |
| C-off | off-diagonal forms (Cor. 4.2) | [proved] §4 |
| C-B | $D_t(r_0,a)\le8a^{-2}+4a^{-1}\mathbb E_{r_0}[(t-\tau_a)^{-1/2};\tau_a<t]$, $a<r_0$ (Lemma 4.3) | [proved] §4 |
| C-bath | $\mathbb E[(t-\tau)^{-1/2};\tau<t]\le\sqrt2+2\sqrt A$ (Lemma 4.4) | [proved] §4 |
| C-A | density of $\tau_a$ on $[\frac12,\infty)$ $\le4C_F\gamma^{1/2}+\varepsilon(\gamma)\le7.76\gamma^{1/2}$, all $a\ge a_1$, $r_0>a$ (Lemma 4.5) | [proved] §4 |
| C-main | **$\sup_{t\ge1}\|P_t\|^{\rm rad}_{1\to\infty}\le\max\{320,10.7+9.7\gamma^{1/4}\}$**, $\gamma\ge100$; exact order $\gamma^{1/4}$ with Cor. cor:B (Thm. 5.1) | [proved] §5; uses no hostile-only item (Remark 5.2(a)) |
| C-ii′ | conj:L(ii) without the exponential factor: $D_u(a,a)-D^{\rm tr}_u\le D_u(a,a)\le16+4\sqrt2u^{-1/2}$, all $a\ge r_1$; makes Remark rem:conditional unconditional | [proved] §6.1 |
| C-ret | $D^{\rm ret}_u\le e^{-\delta_a/2}(16+4\sqrt2\,\mathbb E_a[(u-\tau_{a'})^{-1/2};\tau_{a'}<u])$, all $a>r_1$ | [proved] §6.2 |
| C-ii | **conj:L(ii) for $a\in[a_2,1]$**: $D^{\rm ret}_u\le98e^{-\delta_a/4}(1+u^{-1/2})\le98e^{-0.16(H(0)-H(a))}(1+u^{-1/2})$ (Thm. 6.3) | [proved] §6.3 |
| C-ii-false | conj:L(ii) as stated (all $a\ge a_2$, absolute $c>0$) fails for large $a$; correct exponent is $\delta_a=H(a')-H(a)$ | [numerical + heuristic] §6.4 ($-\log S/\delta_a\approx1.22$, $-\log S/\Delta_a$ from 0.80 down to 0.42 on $a\in[1,4]$, $\gamma=100$) |
| C-ii*-far | corrected (ii*) for $a\ge2-r_1$: $D^{\rm ret}_u\le16.3e^{-\delta_a/4}(1+u^{-1/2})$, $\delta_a\ge0.064\gamma$ (Prop. 6.5) | [proved] §6.4 |
| C-ii*-gap | (ii*) for $1<a<2-r_1$ | [open]; smallest missing lemma (M) in §6.4 (exponent bookkeeping in steps (3)–(4) from start $1$) |

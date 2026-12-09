# Constructor B (second pass) — one-sided support, Problem `prob:halfline` (P111-Q2 / N060)

Author line: Curated by Paata Ivanisvili. Second pass, 2026-12-09. Version 2 (final for this pass; version 1
contained the summary and §§1–3, written about 45 minutes in). Tags: **[proved]** (complete proof written here;
audit pending), **[sketch]**, **[conditional on X]**, **[conjecture]**, **[numerical]**, **[failed]**.

Notation is that of the final paper `paper/reflectionless-products/main.tex`: $\beta=s-d+1\in(0,1)$,
$k(t)=\operatorname{sign}(t)|t|^{-\beta}$, $k(0)=0$; restricted growth $\int(1+|t|)^{-1-\beta}d\nu<\infty$; the
field $W_\nu(t)=\int[k(t-\tau)-k(-\tau)\mathbf 1_{|\tau|>1}]d\nu(\tau)$ at admissible $t$; condition (H1);
Lemma `lem:pointwise` (under (H1): $\nu$ is $k$-reflectionless iff $W_\nu$ is constant $\nu$-a.e.);
Theorem `thm:A` (reduction: $m_{d-1}\otimes\nu$ is reflectionless for $R^s$ iff $\nu$ is $k$-reflectionless).

## Summary (version 2)

* **Problem `prob:halfline` has a NEGATIVE answer, both for densities and for purely atomic measures.**
  [proved, Theorems B1 and B4] (i) $t_+^{\beta/2}dt$ is $k$-reflectionless (details in the next bullet).
  (ii) For every $\lambda>1$ there is $\kappa\in[\beta,1+\beta)$ such that the purely atomic measure
  $\nu_{\lambda,\kappa}=\sum_{j\in\mathbb Z}\lambda^{-j\kappa}\delta_{\lambda^{-j}}$ is $k$-reflectionless. Its atoms accumulate at $0$,
  which is not an atom. In $\mathbb R^d$ this gives countably many parallel hyperplanes $\{x_d=\lambda^{-j}\}$ with weights
  $\lambda^{-j\kappa}$, all on one side of $\{x_d=0\}$. Numerically $\kappa=\kappa^*(\lambda)$ is unique and lies in $(1+\frac\beta2,1+\beta)$.
* **A purely atomic version of Proposition `prop:G`.** [field constancy: numerical plus Poisson-summation sketch;
  failure of reflectionlessness: proved, via Theorem B3] For $\kappa=\beta/2$ the field of $\nu_{\lambda,\kappa}$ is the same at
  every atom (to 12 digits, all $\lambda$ tested), but the measure is not $k$-reflectionless; (H1) fails at the
  accumulation point. So Corollary `cor:discrete` genuinely needs a locally finite support.
* **Problem `prob:full`: Proposition `prop:H` without periodicity.** [proved, using Fall's Liouville theorem]
  If $\nu$ has restricted growth and $W_\nu$ is constant Lebesgue-a.e., then $\nu=c\,m_1$. Hence every $k$-reflectionless
  $\nu$ that satisfies (H1) and has $m_1\ll\nu$ is a multiple of $m_1$ (Proposition B7, §6).
* **Growth threshold (conjecture B6, §5).** All non-atomic half-line examples have $\nu([0,R])\gtrsim R^{1+\beta/2}$: exactly
  $R^{1+\beta/2}$ for $t_+^{\beta/2}$, and $R^{\kappa^*}$ with $\kappa^*>1+\beta/2$ for the atomic ones. For self-similar measures
  with exponent $\kappa\in(\beta,1+\beta/2)$ there is a Mellin energy obstruction [sketch + numerical]. Theorem B3 handles
  $\kappa<\beta$. The symbol changes sign exactly at $\kappa=1+\beta/2$. Conjecture: a half-line $k$-reflectionless measure with
  $\nu([0,R])=o(R^{1+\beta/2})$ is a single atom.
* **Openness re-check (§8).** We found no work after 2026-12-06 on these questions. The 2026 items found concern
  integer-dimensional Riesz transforms.

### Version-1 summary (kept)

* **Problem `prob:halfline` has a NEGATIVE answer.** [proved, Theorem B1] The measure
  $$\nu_{\rm reg}=t_+^{\beta/2}\,dt$$
  is $k$-reflectionless. It is supported on $[0,\infty)$ and is not an atom. In $\mathbb R^d$: the half-space measure
  $(x_d)_+^{(s-d+1)/2}\,dm_d$ is reflectionless for the $s$-Riesz transform, $s\in(d-1,d)$. Proposition `prop:G` of the
  paper scanned only the exponents $-1<\gamma<\beta-1$ (absolutely convergent field), but restricted growth allows
  $\gamma<\beta$; in the renormalized range $\beta-1<\gamma<\beta$ the exponent $\gamma=\beta/2$ (the "regular" edge
  exponent, the blow-up of the density $(1-v^2)^{\beta/2}$ of Lemma `lem:freefield` at an endpoint) has constant field.
  Among all $t_+^\gamma dt$ with $-1<\gamma<\beta$ it is the only $k$-reflectionless one.
* **Problem `prob:mixed` has a POSITIVE answer.** [proved, Theorem B2] The measure
  $$\nu_{\rm mix}=\delta_{-1}+\frac{\sin(\pi\beta/2)}{\pi}\,t_+^{\beta/2}\Big(\frac1{1+t}+\frac{2-\beta}{2\beta}\Big)dt$$
  is $k$-reflectionless; it has an atom and a nonzero absolutely continuous part. In $\mathbb R^d$,
  $\mathcal H^{d-1}|_{\{x_d=-1\}}+\frac{\sin(\pi\beta/2)}{\pi}(x_d)_+^{\beta/2}\big(\frac1{1+x_d}+\frac{2-\beta}{2\beta}\big)dm_d$
  is reflectionless for $R^s$ and is neither absolutely continuous nor singular with respect to $m_d$. This replaces the
  numerical evidence of \S`subsec:mixed` by an explicit closed form. The key identity (screening of an exterior atom) is
  $$\frac{\sin(\pi\beta/2)}{\pi}\int_0^\infty k(t-\tau)\,\frac{\tau^{\beta/2}}{1+\tau}\,d\tau=-(1+t)^{-\beta}\qquad(t>0).$$
  It is proved by a Mellin transform; potential-theoretically it is the Poisson kernel of the half-line for the
  symmetric $\beta$-stable process.
* **Positive result: the "sub-$\beta$" class.** [proved, Theorem B3] If $\nu\ne0$ is $k$-reflectionless,
  $\operatorname{supp}\nu\subset[0,\infty)$ and $\int_{[1,\infty)}\tau^{-\beta}d\nu(\tau)<\infty$, then $\nu=c\,\delta_p$. This
  contains Theorem `thm:F` (finite $\nu$). It also contains every half-line measure with $\nu([0,R])\lesssim R^a$, $a<\beta$,
  or $\nu([0,R])\lesssim R^\beta(\log R)^{-1-\varepsilon}$. The proof is a virial identity with the compactly supported
  monotone test functions $(R-t)_+$, plus a doubling-scale selection.
* **Status of the growth range.** Every non-atomic half-line example we have has $\nu([0,R])\asymp R^{1+\beta/2}$.
  Theorem B3 excludes $\int^\infty\tau^{-\beta}d\nu<\infty$ (roughly growth $\le R^\beta$). The range in between is open;
  conjecture B6 below says that $\nu([0,R])=o(R^{1+\beta/2})$ forces a single atom.

---------------------------------------------------------------------------------------------------------------

## 1. Theorem B1: the regular half-line density is reflectionless [proved]

**Lemma 1.1 (renormalized power fields).** Let $\beta-1<\gamma<\beta$. The integral
$$N(\gamma)=\int_0^\infty\big[k(1-u)+u^{-\beta}\big]u^\gamma\,du$$
converges absolutely, and
$$N(\gamma)=B(\gamma+1,1-\beta)-B(\beta-\gamma-1,1-\beta)=\Gamma(1-\beta)\Big[\frac{\Gamma(\gamma+1)}{\Gamma(\gamma+2-\beta)}-\frac{\Gamma(\beta-\gamma-1)}{\Gamma(-\gamma)}\Big],$$
where $B(a,b)=\Gamma(a)\Gamma(b)/\Gamma(a+b)$ (here $\beta-\gamma-1\in(-1,0)$, so this is the meromorphic continuation of
the Beta integral). Moreover, $N(\gamma)=0$ for $\gamma\in(\beta-1,\beta)$ if and only if $\gamma=\beta/2$.

*Proof.* Convergence: on $(0,1)$ the integrand is $[(1-u)^{-\beta}+u^{-\beta}]u^\gamma$, integrable because $\gamma-\beta>-1$;
on $(1,\infty)$ it is $[u^{-\beta}-(u-1)^{-\beta}]u^\gamma$, integrable near $1$, and $|u^{-\beta}-(u-1)^{-\beta}|\le\beta(u-1)^{-1-\beta}$,
so it is $O(u^{\gamma-1-\beta})$ at infinity with $\gamma-1-\beta<-1$. On $(0,1)$:
$\int_0^1[(1-u)^{-\beta}+u^{-\beta}]u^\gamma du=B(\gamma+1,1-\beta)+\frac1{\gamma+1-\beta}$. On $(1,\infty)$ substitute $u=1/v$:
$$S(\gamma):=\int_1^\infty[u^{-\beta}-(u-1)^{-\beta}]u^\gamma du=\int_0^1v^{\beta-\gamma-2}\big[1-(1-v)^{-\beta}\big]dv .$$
Since $1-(1-v)^{-\beta}=O(v)$ as $v\to0$ and $(1-v)^{-\beta}$ is integrable at $v=1$, the right side is holomorphic in $\gamma$ on
$\{\operatorname{Re}\gamma<\beta\}$. For real $\gamma<\beta-1$ both pieces can be integrated separately:
$S(\gamma)=\frac1{\beta-\gamma-1}-B(\beta-\gamma-1,1-\beta)$. The right side is meromorphic in $\gamma$ (its only possible
pole in $\{\operatorname{Re}\gamma<\beta\}$ is at $\gamma=\beta-1$, where $\Gamma(\beta-\gamma-1)\sim\frac1{\beta-\gamma-1}$ and the poles
cancel), so by the identity theorem the formula holds on $(\beta-1,\beta)$ too. Adding:
$N(\gamma)=B(\gamma+1,1-\beta)-B(\beta-\gamma-1,1-\beta)$. Write $s=\gamma+1$. By $\Gamma(w)\Gamma(1-w)=\pi/\sin\pi w$ with $w=s$ and
$w=\beta-s$,
$$\frac{\Gamma(\beta-s)}{\Gamma(1-s)}=\frac{\Gamma(s)\Gamma(\beta-s)\sin\pi s}{\pi},\qquad\frac{\Gamma(s)}{\Gamma(s+1-\beta)}=\frac{\Gamma(s)\Gamma(\beta-s)\sin\pi(\beta-s)}{\pi},$$
so $N(\gamma)=\frac{\Gamma(1-\beta)\Gamma(s)\Gamma(\beta-s)}{\pi}\big[\sin\pi(\beta-s)-\sin\pi s\big]
=-\frac{2\cos(\pi\beta/2)\,\Gamma(1-\beta)\Gamma(s)\Gamma(\beta-s)}{\pi}\sin\pi\big(s-\tfrac\beta2\big)$. For $s\in(\beta,1+\beta)$,
$\Gamma(s)\ne0,\infty$; $\Gamma(\beta-s)$ is finite and nonzero ($\beta-s\in(-1,0)$); $\cos(\pi\beta/2)\ne0$; and
$\sin\pi(s-\frac\beta2)=0$ with $s-\frac\beta2\in(\frac\beta2,1+\frac\beta2)$ iff $s-\frac\beta2=1$, i.e. $\gamma=\beta/2$. $\square$

(Check of the special value: $\frac{\Gamma(\beta/2-1)}{\Gamma(-\beta/2)}=\frac{\Gamma(\beta/2)/(\beta/2-1)}{\Gamma(1-\beta/2)/(-\beta/2)}=\frac{\Gamma(1+\beta/2)}{\Gamma(2-\beta/2)}$.)

**Theorem B1.** Let $\nu=t_+^{\beta/2}dt$. Then $\nu$ has restricted growth, satisfies (H1), every point of $\mathbb R$ is
admissible, and $W_\nu$ is constant on $[0,\infty)$. Hence $\nu$ is $k$-reflectionless. Consequently, for every
$d\ge2$ and $s\in(d-1,d)$, $\mu=(x_d)_+^{(s-d+1)/2}dm_d$ is reflectionless for the $s$-Riesz transform; it is
supported on a closed half-space and is not a multiple of $m_d$ or of a sum of hyperplane measures. Moreover, among the
measures $t_+^\gamma dt$, $-1<\gamma<\beta$ (exactly the exponents giving local finiteness and restricted growth),
$t_+^{\gamma}dt$ is $k$-reflectionless iff $\gamma=\beta/2$.

*Proof.* Restricted growth: $\int_1^\infty t^{\beta/2-1-\beta}dt<\infty$. (H1) and admissibility: the density is
bounded on bounded sets and $|k|$ is locally integrable. For $t\ge0$, $0$ and $t$ are admissible, and by
Lemma `lem:field`(b) and the substitution $\tau=tu$ ($t>0$),
$$W_\nu(t)-W_\nu(0)=\int_0^\infty[k(t-\tau)+\tau^{-\beta}]\tau^{\beta/2}d\tau=t^{1-\beta/2}N(\beta/2)=0 .$$
So $W_\nu=W_\nu(0)$ on $[0,\infty)\supset\operatorname{supp}\nu$, and Lemma `lem:pointwise` gives reflectionlessness. The
statement in $\mathbb R^d$ follows from Theorem `thm:A` ($m_{d-1}\otimes t_+^{\beta/2}dt=(x_d)_+^{\beta/2}dm_d$).

Uniqueness among powers. For $\gamma\in(\beta-1,\beta)$, the same computation gives $W(t)-W(0)=N(\gamma)t^{1-\beta+\gamma}$,
which is non-constant for $\gamma\ne\beta/2$ (Lemma 1.1); (H1) holds when $\gamma>\frac\beta2-1$ (near $0$:
$\iint_{[0,1]^2}|t-\tau|^{-\beta}(t\tau)^\gamma<\infty$ iff $2\gamma+2-\beta>0$), so Lemma `lem:pointwise` excludes these $\gamma$.
For $\gamma\in(\frac\beta2-1,\beta-1)$ the field is absolutely convergent and equals $M(\gamma)t^{1-\beta+\gamma}+{\rm const}$ with
$M(\gamma)\ne0$ (proof of Proposition `prop:G`(i)), excluded likewise. For $\gamma=\beta-1$, scaling gives
$W(\lambda t)-W(\lambda t')=W(t)-W(t')$, hence $W(t)=A\log t+B$ on $(0,\infty)$ for some constant $A$; $A\ne0$ should follow
from the pole of $N$ at $\gamma=\beta-1$ [sketch; not needed for the main claim]. $\gamma=\frac\beta2-1$ is Proposition `prop:G`. For $-1<\gamma<\frac\beta2-1$, (H1) fails only at $0$; test
functions supported in $(\frac12,\infty)$ see a non-constant field [sketch: localized version of Lemma `lem:pointwise`].
$\square$

*Second proof (blow-up of Lemma `lem:freefield`).* For $L>0$ let $\nu_L=s^{\beta/2}(2-s/L)^{\beta/2}\mathbf 1_{[0,2L]}(s)ds$, the image of
$(1-v^2)_+^{\beta/2}dv$ under $v\mapsto L(1+v)$ times $L^{1-\beta/2}$. Lemma `lem:freefield` gives, for $0<y<y'<2L$,
$W_{\nu_L}(y)-W_{\nu_L}(y')=C_\beta L^{-\beta/2}(y-y')$. As $L\to\infty$, $\nu_L\uparrow2^{\beta/2}s_+^{\beta/2}ds$ on compacts, the
integrand $[k(y-s)-k(y'-s)]$ is $O(s^{-1-\beta})$ uniformly, and dominated convergence yields zero field differences for
$s_+^{\beta/2}ds$ on $(0,\infty)$. (Independent of Lemma 1.1.)

*Why it was missed.* Proposition `prop:G`(i) only treats $-1<\gamma<\beta-1$; the two zeros of the Mellin symbol in the
admissible range are $\gamma=\frac\beta2-1$ (singular edge, boundary defect $\Theta g(0)$) and $\gamma=\frac\beta2$ (regular edge,
no defect). They are the two Martin kernels $x^{\beta/2-1}$ (pole at $0$) and $x^{\beta/2}$ (pole at $\infty$) of the
symmetric $\beta$-stable process killed on leaving $(0,\infty)$; see §4.

[numerical] `code_B/check_regular_halfline.py`: for $\beta\in\{0.3,0.5,0.8,0.95\}$ (40 digits), $N(\beta/2)$ and field
differences $W(1)-W(2.5)$, $W(0.2)-W(7)$ of $t_+^{\beta/2}$ are $<10^{-38}$. Controls: $N(\gamma)$ at $\gamma=\beta/2-0.1,\beta/2+0.04$
and $W(-1)-W(1)$ agree with the closed forms to all 20 digits printed.

## 2. Theorem B2: an explicit reflectionless measure with an atom and a density [proved]

**Lemma 2.1 (screening identity).** For $t>0$,
$$\frac{\sin(\pi\beta/2)}{\pi}\int_0^\infty k(t-\tau)\frac{\tau^{\beta/2}}{1+\tau}d\tau=-(1+t)^{-\beta},$$
the integral being absolutely convergent.

*Proof.* Let $\rho(\tau)=\tau_+^{\beta/2}(1+\tau)^{-1}$, $L(t)=\int_0^\infty k(t-\tau)\rho(\tau)d\tau$. For $0<x<\beta/2$, by Tonelli and
$\tau=t/u$-type scaling,
$$\int_0^\infty t^{x-1}\!\!\int_0^\infty|k(t-\tau)|\rho(\tau)d\tau\,dt=\int_0^\infty\rho(\tau)\tau^{x-\beta}d\tau\cdot\int_0^\infty u^{x-1}|u-1|^{-\beta}du<\infty,$$
since $\int u^{x-1}|u-1|^{-\beta}du<\infty$ iff $0<x<\beta$, and $\int\tau^{x-\beta/2}(1+\tau)^{-1}d\tau<\infty$ iff $\frac\beta2-1<x<\frac\beta2$.
Hence $L(t)$ converges absolutely for a.e. $t$; in fact for every $t>0$ ($\rho$ is bounded near $t$ and
$|k(t-\tau)|\rho(\tau)=O(\tau^{-1-\beta/2})$), and $L$ is continuous on $(0,\infty)$ (local $L^1$-continuity of translations of
$k$, and a uniform tail bound). For $z=x+iy$, $0<x<\beta/2$, Fubini gives the Mellin transform
$$\widetilde L(z):=\int_0^\infty t^{z-1}L(t)dt=\widetilde\rho(z+1-\beta)\,h(z),\quad h(z)=\int_0^\infty u^{z-1}k(u-1)du=-B(z,1-\beta)+B(\beta-z,1-\beta),$$
$\widetilde\rho(w)=\int_0^\infty\tau^{w-1}\rho(\tau)d\tau=\frac{\pi}{\sin\pi(w+\beta/2)}$ ($0<\operatorname{Re}(w+\frac\beta2)<1$). By the reflection formula as in
Lemma 1.1, $h(z)=\frac{\Gamma(1-\beta)\Gamma(z)\Gamma(\beta-z)}{\pi}[\sin\pi z-\sin\pi(\beta-z)]
=\frac{2\cos(\pi\beta/2)\Gamma(1-\beta)\Gamma(z)\Gamma(\beta-z)}{\pi}\sin\pi(z-\tfrac\beta2)$, and
$\sin\pi(z+1-\beta+\frac\beta2)=-\sin\pi(z-\frac\beta2)\ne0$ in the strip. Hence
$$\frac{\sin(\pi\beta/2)}{\pi}\widetilde L(z)=-\frac{2\sin(\pi\beta/2)\cos(\pi\beta/2)\Gamma(1-\beta)}{\pi}\Gamma(z)\Gamma(\beta-z)=-\frac{\Gamma(z)\Gamma(\beta-z)}{\Gamma(\beta)},$$
using $\Gamma(\beta)\Gamma(1-\beta)=\pi/\sin\pi\beta$. The right side is the Mellin transform of $-(1+t)^{-\beta}$ on
$0<\operatorname{Re}z<\beta$ (Beta integral). Both $\frac{\sin(\pi\beta/2)}\pi L$ and $-(1+t)^{-\beta}$ are continuous, with absolutely convergent
Mellin integrals on the line $\operatorname{Re}z=x$; after $t=e^u$ these are Fourier transforms of $L^1(\mathbb R)$ functions, so
uniqueness of the Fourier transform gives equality a.e., hence everywhere on $(0,\infty)$. $\square$

**Theorem B2.** Let $c_\beta=\frac{\sin(\pi\beta/2)}{\pi}$ and
$$\nu=\delta_{-1}+c_\beta\,t_+^{\beta/2}\Big(\frac1{1+t}+\frac{2-\beta}{2\beta}\Big)dt .$$
Then $\nu$ is $k$-reflectionless. In $\mathbb R^d$, $\mu=m_{d-1}\otimes\nu$, i.e. the hyperplane measure on $\{x_d=-1\}$ plus the density
$c_\beta(x_d)_+^{\beta/2}(\frac1{1+x_d}+\frac{2-\beta}{2\beta})$ with respect to $m_d$, is reflectionless for $R^s$. It is
neither absolutely continuous nor singular with respect to $m_d$, which answers Problem `prob:mixed` positively.
Its support $\{-1\}\cup[0,\infty)$ has the bounded gap $(-1,0)$, with an atom at the left endpoint and a regular edge
(density $\asymp\operatorname{dist}^{\beta/2}$) at the right endpoint.

*Proof.* $\nu$ is locally finite with restricted growth (density $O(t^{\beta/2})$). (H1): the density is bounded on
bounded sets, the atom is at distance $1$ from $[0,\infty)$, and $k(0)=0$. Every point except possibly $-1$ is
admissible, and $-1$ is admissible. Write $\nu=\nu_1+c_1\nu_2$ with $\nu_1=\delta_{-1}+c_\beta\rho\,dt$,
$\nu_2=t_+^{\beta/2}dt$, $c_1=c_\beta\frac{2-\beta}{2\beta}$; $W_\nu=W_{\nu_1}+c_1W_{\nu_2}$ at admissible points.
*$\nu_1$.* $\int(1+|\tau|)^{-\beta}d\nu_1<\infty$, so $W_{\nu_1}(t)=V_1(t)-\int k(-\tau)\mathbf 1_{|\tau|>1}d\nu_1(\tau)$ with
$V_1(t)=\int k(t-\tau)d\nu_1(\tau)$ (convention $k(0)=0$). For $t>0$: $V_1(t)=(1+t)^{-\beta}-(1+t)^{-\beta}=0$ by Lemma 2.1. At $t=-1$:
$V_1(-1)=-c_\beta\int_0^\infty(1+\tau)^{-1-\beta}\tau^{\beta/2}d\tau=-c_\beta B(1+\frac\beta2,\frac\beta2)=:-m_0$. So
$W_{\nu_1}(-1)-W_{\nu_1}(t)=-m_0$ for all $t>0$.
*$\nu_2$.* By Theorem B1, $W_{\nu_2}$ is constant on $[0,\infty)$, and
$$D:=W_{\nu_2}(-1)-W_{\nu_2}(0)=\int_0^\infty[\tau^{-\beta}-(1+\tau)^{-\beta}]\tau^{\beta/2}d\tau .$$
With $\tau^{-\beta}-(1+\tau)^{-\beta}=\beta\int_0^1(\tau+\theta)^{-1-\beta}d\theta$ and Tonelli,
$D=\beta\int_0^1\theta^{-\beta/2}d\theta\cdot B(1+\frac\beta2,\frac\beta2)=\frac{\beta}{1-\beta/2}B(1+\frac\beta2,\frac\beta2)>0$ (substitute $\tau=\theta u$:
$\int_0^\infty\tau^{\beta/2}(\tau+\theta)^{-1-\beta}d\tau=\theta^{-\beta/2}B(1+\frac\beta2,\frac\beta2)$).
*Balance.* $W_\nu(-1)-W_\nu(t)=-m_0+c_1D$ for $t>0$, and $c_1D=c_\beta\frac{2-\beta}{2\beta}\cdot\frac{2\beta}{2-\beta}B(1+\frac\beta2,\frac\beta2)=m_0$.
So $W_\nu$ is constant on $\{-1\}\cup(0,\infty)$, which carries $\nu$; Lemma `lem:pointwise` applies. The statement in
$\mathbb R^d$ is Theorem `thm:A`; $\mu$ charges the null set $\{x_d=-1\}$ and has a nonzero density part. $\square$

*Remarks.* (1) Dilations preserve $k$-reflectionlessness (the paper's dilation remark, $\ell_{\nu_h}(g)=h^{-\beta}\ell_\nu(g\circ D_h)$),
and so do translations and positive multiples. Hence for every $a>0$ and $w>0$ the measure
$w\,(D_a)_\#\nu=w\big[\delta_{-a}+c_\beta a^{-1-\beta/2}t_+^{\beta/2}\big(\frac a{a+t}+\frac{2-\beta}{2\beta}\big)dt\big]$ is $k$-reflectionless;
it has an atom at $-a$, the gap $(-a,0)$, and a regular edge at $0$. (2) Without the regular part ($c_1=0$) the atom is unbalanced ($W(-1)-W(0+)=-m_0<0$), as
Theorem B3 predicts: $\delta_{-1}+c_\beta\rho\,dt$ has $\int\tau^{-\beta}d\nu<\infty$. (3) The density $c_\beta\rho$ is the Poisson kernel
$P_{(0,\infty)}(t,-1)=\frac{\sin(\pi\beta/2)}{\pi}\frac{(t/1)^{\beta/2}}{t+1}$ of the half-line for the symmetric $\beta$-stable process
[literature: M. Riesz; Blumenthal–Getoor–Ray 1961]; Lemma 2.1 is the field form of the Ikeda–Watanabe identity
$(-\Delta)^{\beta/2}P_D(\cdot,z)=j(\cdot-z)$ on $D$, via $W_\nu'=c(-\Delta)^{\beta/2}\nu$ (§4).

[numerical] `code_B/check_regular_halfline.py`: Lemma 2.1 at $t\in\{0.3,1,4.7\}$ and $W_\nu(-1)-W_\nu(q)$, $q\in\{0.5,2,10\}$, are
$<10^{-39}$ for $\beta\in\{0.3,0.5,0.8,0.95\}$; the unbalanced value $-m_0$ is reproduced to 20 digits.

## 3. Theorem B3: half-line measures with $\int^\infty\tau^{-\beta}d\nu<\infty$ are single atoms [proved]

**Theorem B3.** Let $\nu\ne0$ be $k$-reflectionless with $\operatorname{supp}\nu\subset[0,\infty)$ and
$T(1):=\int_{[1,\infty)}\tau^{-\beta}d\nu(\tau)<\infty$. Then $\nu=c\,\delta_p$. (Same for $\operatorname{supp}\nu\subset(-\infty,0]$ by
reflection.) In particular this holds if $\nu([0,R])\le CR^a$ for large $R$ with $a<\beta$, or if
$\nu([0,R])\le CR^\beta(\log R)^{-1-\varepsilon}$.

*Proof.* *Step 1 (absolute convergence).* For $h\in\operatorname{Lip}_0(\mathbb R)$ the integral
$Q(h)=\iint_{t\ne\tau}k(t-\tau)[h(\tau)-h(t)]d\nu(t)d\nu(\tau)$ converges absolutely. Let $\operatorname{supp}h\subset[-A,A]$. Where
$|t-\tau|\le1$ the integrand is at most $\operatorname{Lip}(h)|t-\tau|^{1-\beta}\le\operatorname{Lip}(h)$ and vanishes unless both points lie in
$[-A-1,A+1]$, a set of finite $\nu\times\nu$ measure. Where $|t-\tau|>1$ it is at most $|t-\tau|^{-\beta}(|h(t)|+|h(\tau)|)$, and for
$t\in[-A,A]$: $\int_{|\tau-t|>1}|t-\tau|^{-\beta}d\nu(\tau)\le\nu([0,2A+2])+2^\beta\int_{\tau>2A+2}\tau^{-\beta}d\nu<\infty$ (there $|t-\tau|\ge\tau/2$).
*Step 2.* If $\int g\,d\nu=0$, then $Q(g)=2\ell_\nu(g)$: split $\mathbb R^2$ into $J\times J$, $J^c\times J$, $J\times J^c$, $J^c\times J^c$ for a
bounded open $J$ with $\operatorname{dist}(\operatorname{supp}g,J^c)>0$, exactly as in the proof of Lemma `lem:Q`(a); all pieces converge
absolutely by Step 1, the mixed pieces give $2\int_{J^c}k(g\nu)d\nu$, and \eqref{eq:local1} gives the claim.
*Step 3.* Fix $e\in\operatorname{Lip}_0$ with $\int e\,d\nu=1$ and set $\gamma=Q(e)$. For $h\in\operatorname{Lip}_0$, $g=h-(\int h\,d\nu)e$ has mean
zero, so $0=2\ell_\nu(g)=Q(h)-\gamma\int h\,d\nu$: $Q(h)=\gamma\int h\,d\nu$ for all $h\in\operatorname{Lip}_0$.
*Step 4.* For $R>0$ let $h_R(t)=(R-|t|)_+$; on $[0,\infty)\supset\operatorname{supp}\nu$ it equals $(R-t)_+$ and is non-increasing, so for
$t\ne\tau$ in $[0,\infty)$, $k(t-\tau)[h_R(\tau)-h_R(t)]=|t-\tau|^{-\beta}|h_R(t)-h_R(\tau)|\ge0$. Thus $Q(h_R)\ge0$ and
$Q(h_R)=\gamma H(R)$, $H(R)=\int(R-t)_+d\nu(t)$. Since $H(R)>0$ for $R>\min\operatorname{supp}\nu$, $\gamma\ge0$.
*Step 5 (upper bound).* For $t,\tau\ge0$: $|h_R(t)-h_R(\tau)|\le\min(|t-\tau|,R)$, and it vanishes if $t,\tau\ge R$. By symmetry
$$Q(h_R)\le2\int_{[0,R)}\int_{[0,\infty)}|t-\tau|^{-\beta}\min(|t-\tau|,R)\,d\nu(\tau)d\nu(t)\le2\nu([0,R))\big[(2R)^{1-\beta}\nu([0,2R))+2^\beta R\,T(2R)\big],$$
with $T(r)=\int_{[r,\infty)}\tau^{-\beta}d\nu$ (for $\tau<2R$ use $|t-\tau|^{1-\beta}\le(2R)^{1-\beta}$; for $\tau\ge2R>2t$ use $|t-\tau|\ge\tau/2$).
*Step 6.* $H(R)\ge\frac R2\nu([0,\frac R2])$. Hence, whenever $\nu([0,R/2])>0$,
$$\gamma\le4\,\frac{\nu([0,R))}{\nu([0,R/2])}\Big[2^{1-\beta}R^{-\beta}\nu([0,2R))+2^\beta T(2R)\Big].\tag{3.1}$$
*Step 7.* $T(1)<\infty$ implies $T(2R)\to0$ and $R^{-\beta}\nu([0,2R))\le R^{-\beta}\nu([0,1))+2^\beta\int_{[1,2R)}(\tau/2R)^\beta\tau^{-\beta}d\nu(\tau)\to0$
(dominated convergence). Also $f(r):=\nu([0,r])\le\nu([0,1))+r^\beta T(1)\le Cr^\beta$ for $r\ge1$. If $f(2^{j+1})>4f(2^j)$ held for all
$j\ge j_0$ (with $f(2^{j_0})>0$), then $f(2^j)\ge4^{j-j_0}f(2^{j_0})$, contradicting $f(2^j)\le C2^{j\beta}$, $\beta<2$. So for infinitely many
$j$, $R=2^{j+1}$ gives $\nu([0,R))/\nu([0,R/2])\le4$, and (3.1) yields $\gamma\le\liminf o(1)=0$. Thus $\gamma=0$.
*Step 8.* $\gamma=0$ gives $Q(h_R)=0$ for all $R>0$, i.e. $h_R(t)=h_R(\tau)$ for $\nu\times\nu$-a.e. off-diagonal $(t,\tau)$, for every
rational $R>0$. But for $0\le t<\tau$ and rational $R\in(t,\tau)$, $h_R(t)>0=h_R(\tau)$. So $\nu\times\nu$ is carried by the diagonal,
and as in the proof of Theorem `thm:F`, $\operatorname{supp}\nu$ is a single point. Growth corollaries: $\int_{[1,\infty)}\tau^{-\beta}d\nu=
\lim[\tau^{-\beta}f(\tau)]_1^R+\beta\int_1^\infty\tau^{-1-\beta}f(\tau)d\tau$ (Stieltjes), finite under either growth bound. $\square$

*Remark (what fails beyond).* If $T(1)=\infty$, $Q(h_R)$ diverges. The renormalized identity is
$\gamma_*+\int_{[1,2R)}\tau^{-\beta}d\nu=\frac{D(R)+E(R)}{H(R)}$ with $D,E\ge0$ explicit (§5). Both sides grow like $R^{-\beta}\nu([0,R])$
for regular growth, so no contradiction follows from orders of magnitude, and indeed $t_+^{\beta/2}$ satisfies it.

## 4. Purely atomic, self-similar half-line measures

Fix $\lambda>1$ and $0<\kappa<1+\beta$, and put $p_j=\lambda^{-j}$, $w_j=\lambda^{-j\kappa}$ ($j\in\mathbb Z$),
$$\nu_{\lambda,\kappa}=\sum_{j\in\mathbb Z}w_j\,\delta_{p_j}.$$
*Basic facts.* $\nu=\nu_{\lambda,\kappa}$ is locally finite: $\sum_{j\ge0}w_j<\infty$ because $\kappa>0$, and a bounded set
contains only finitely many $p_j$ with $j<0$. It has restricted growth iff $\kappa<1+\beta$. Its support is
$\{0\}\cup\{p_j\}\subset[0,\infty)$, and $0$ is not an atom; $\nu([0,R])\asymp R^\kappa$ for $R\ge1$. We have
$\int_{[1,\infty)}\tau^{-\beta}d\nu=\sum_{m\ge0}\lambda^{m(\kappa-\beta)}<\infty$ iff $\kappa<\beta$. (H1) holds iff $\kappa>\beta/2$: for
$0\le i<j$, $\lambda^{-i}(1-\lambda^{-1})\le p_i-p_j\le\lambda^{-i}$, so the pairs in $[0,1]$ contribute
$\asymp\sum_{i\ge0}\sum_{d\ge1}\lambda^{-i\kappa}\lambda^{-(i+d)\kappa}\lambda^{i\beta}$, finite iff $2\kappa>\beta$; any other bounded interval meets
finitely many atoms away from $0$. Every atom is admissible: the other atoms near $p_j$ are at distance at least
$p_j(1-\lambda^{-1})$, and the total mass near $0$ is finite. Since $(S_\lambda)_\#\nu=\lambda^{-\kappa}\nu$ for $S_\lambda(t)=\lambda t$,
$\nu$ is *$(\lambda,\kappa)$-self-similar*.

**Lemma 4.1 (scaling).** For admissible $p,q$: $W_\nu(\lambda p)-W_\nu(\lambda q)=\lambda^{\kappa-\beta}\,[W_\nu(p)-W_\nu(q)]$. Consequently
$\delta_j:=W_\nu(p_j)-W_\nu(p_{j+1})=\lambda^{(\beta-\kappa)j}\delta_0$. If $\kappa<\beta$, the same holds for the absolutely convergent
unrenormalized field $V(t)=\int k(t-\tau)d\nu(\tau)$: $V(p_j)=\lambda^{(\beta-\kappa)j}V(p_0)$.

*Proof.* $\nu=\lambda^\kappa(S_\lambda)_\#\nu$ gives $\int F\,d\nu=\lambda^\kappa\int F(\lambda\sigma)d\nu(\sigma)$. Apply it to
$F(\tau)=k(\lambda p-\tau)-k(\lambda q-\tau)$ (Lemma `lem:field`(b)) and use $k(\lambda x)=\lambda^{-\beta}k(x)$; $\lambda p_j=p_{j-1}$. $\square$

**Proposition 4.2.** Let $\beta/2<\kappa<1+\beta$. Then $\nu_{\lambda,\kappa}$ is $k$-reflectionless iff $\delta_0(\lambda,\kappa)=0$, where
$$\delta_0=(1+\lambda^{-\kappa})(1-\lambda^{-1})^{-\beta}-S_2-S_3,\qquad S_2=\sum_{i\ge2}\lambda^{-i\kappa}\big[(\lambda^{-1}-\lambda^{-i})^{-\beta}-(1-\lambda^{-i})^{-\beta}\big],$$
$$S_3=\sum_{m\ge1}\lambda^{m\kappa}\big[(\lambda^m-1)^{-\beta}-(\lambda^m-\lambda^{-1})^{-\beta}\big].$$
*Proof.* (H1) holds, so Lemma `lem:pointwise` applies; $\nu$ is carried by its atoms, each of positive mass, so
reflectionless $\iff$ $W_\nu$ is constant on $\{p_j\}$ $\iff$ $\delta_j=0$ for all $j$ $\iff$ $\delta_0=0$ (Lemma 4.1). The series is
$\delta_0=\sum_iw_i[k(p_0-p_i)-k(p_1-p_i)]$ (Lemma `lem:field`(b), $k(0)=0$): the terms $i=0,1$ give the first term, $i\ge2$ give
$-S_2$, and $i=-m\le-1$ give $-S_3$. All terms of $S_2,S_3$ are positive. $\square$

**Theorem B4 [proved].** For every $\lambda>1$ there is $\kappa\in[\beta,1+\beta)$ with $\delta_0(\lambda,\kappa)=0$. For every such $\kappa$,
$\nu_{\lambda,\kappa}$ is $k$-reflectionless. Consequently there are purely atomic $k$-reflectionless measures with infinitely many atoms
supported in $[0,\infty)$; in $\mathbb R^d$, $\mu=\sum_{j\in\mathbb Z}\lambda^{-j\kappa}\mathcal H^{d-1}|_{\{x_d=\lambda^{-j}\}}$ is reflectionless for $R^s$, a
family of parallel hyperplanes accumulating at the hyperplane $\{x_d=0\}$, which carries no mass.

*Proof.* (a) *Continuity.* On compact subsets of $(0,1+\beta)$ the series converge uniformly: the terms of $S_2$ are at most
$\lambda^{-i\kappa}(\lambda^{-1}-\lambda^{-2})^{-\beta}$; by the mean value theorem the terms of $S_3$ are at most
$\lambda^{m\kappa}\beta(1-\lambda^{-1})(\lambda^m-1)^{-1-\beta}\le C\lambda^{m(\kappa-1-\beta)}$. So $\delta_0(\lambda,\cdot)$ is continuous on $(0,1+\beta)$.
(b) *$\delta_0\to-\infty$ as $\kappa\uparrow1+\beta$.* The first term is bounded and $S_2\ge0$. By the mean value theorem with
$\xi<\lambda^m$, each term of $S_3$ is at least $\beta(1-\lambda^{-1})\lambda^{m(\kappa-1-\beta)}$, so
$S_3\ge\beta(1-\lambda^{-1})\frac{\lambda^{\kappa-1-\beta}}{1-\lambda^{\kappa-1-\beta}}\to\infty$.
(c) *$\delta_0>0$ for $\beta/2<\kappa<\beta$.* Let $h(t)=(R-|t|)_+$ with $R>p_1$. As in Step 4 of Theorem B3,
$Q(h)=\iint_{t\ne\tau}|t-\tau|^{-\beta}|h(t)-h(\tau)|d\nu d\nu>0$ (the atoms $p_j<R$ have distinct values of $h$). Here $\kappa<\beta$, and for each atom
$\sum_{i\ne j}w_i|p_j-p_i|^{-\beta}\le C\lambda^{j(\beta-\kappa)}$: the atoms $i>j$ have total mass $\le C\lambda^{-j\kappa}$ at distance
$\ge p_j(1-\lambda^{-1})$, and $\sum_{i<j}w_i(p_i(1-\lambda^{-1}))^{-\beta}\le C\sum_{i<j}\lambda^{i(\beta-\kappa)}$. Since
$\sum_{j:\,p_j<R}w_j\lambda^{j(\beta-\kappa)}=\sum\lambda^{-j(2\kappa-\beta)}<\infty$, the integral
$\iint_{t\ne\tau}|k(t-\tau)||h(t)|d\nu d\nu$ is finite. Fubini and the oddness of $k$ give $Q(h)=-2\int hV\,d\nu$. By Lemma 4.1,
$Q(h)=-2V(p_0)\sum_jw_jh(p_j)\lambda^{j(\beta-\kappa)}$, with a positive finite sum. Hence $V(p_0)<0$ and
$\delta_0=V(p_0)-V(p_1)=V(p_0)(1-\lambda^{\beta-\kappa})>0$.
(d) Pick $\kappa_0\in(\beta/2,\beta)$. By (a), (b), (c) and the intermediate value theorem, $\delta_0$ vanishes at some
$\kappa\in(\kappa_0,1+\beta)$, and by (c) not in $(\beta/2,\beta)$; so $\kappa\in[\beta,1+\beta)$. Proposition 4.2 applies since $\kappa>\beta/2$.
The statement in $\mathbb R^d$ is Theorem `thm:A`. $\square$

*Remarks.* (1) $\nu_{\lambda,\kappa}$ has the bounded gaps $(p_{j+1},p_j)$, with atoms at both endpoints. It is not covered by Theorem
`thm:F` (infinite mass) or Corollary `cor:discrete` (support not locally finite), and it is not periodic, unlike the
configurations of Theorems `thm:C` and `thm:D`. (2) Theorem B3 is consistent with (c): for $\kappa<\beta$ no root can exist.

[numerical] `code_B/selfsimilar.py` (30 digits; sign scan on $\kappa\in\{0.05,0.10,\dots\}$ and root polishing).
Besides the root at $\kappa=\beta/2$ (Proposition 4.4), $\delta_0(\lambda,\cdot)$ has exactly one sign change in $(\beta/2,1+\beta)$, at
$\kappa^*(\lambda)$:

| $\lambda$ | 1.05 | 1.2 | 1.5 | 2 | 3 | 5 | 10 | 100 |
|---|---|---|---|---|---|---|---|---|
| $\beta=0.3$ ($1+\frac\beta2=1.15$) | 1.150109 | 1.151021 | 1.153914 | 1.159453 | 1.169484 | 1.183760 | 1.202633 | 1.243764 |
| $\beta=0.5$ ($1+\frac\beta2=1.25$) | 1.250408 | 1.252932 | 1.259601 | 1.270946 | 1.289845 | 1.315149 | 1.347067 | 1.412964 |
| $\beta=0.8$ ($1+\frac\beta2=1.4$) | 1.402005 | 1.409759 | 1.425461 | 1.448228 | 1.482352 | 1.524783 | 1.575379 | 1.673755 |

So $\kappa^*(\lambda)$ increases from $1+\frac\beta2$ ($\lambda\to1$, the continuum limit $t_+^{\beta/2}$) towards $1+\beta$
($\lambda\to\infty$). Independent check (`code_B/selfsimilar_cells.py`, direct summation with closed-form geometric
tails): for $\beta=0.5$, $\lambda\in\{1.5,2,5\}$, $|W(p_j)-W(p_0)|\le10^{-28}$ for $j\in\{-3,-1,1,2,5,9\}$; at $\kappa^*+0.01$ the
difference is $\approx0.1$.

**Proposition 4.4 (constant field on every atom is not enough).** Let $\kappa=\beta/2$. Then $\nu_{\lambda,\beta/2}$ is not
$k$-reflectionless [proved], although $W(p_j)$ is the same for all $j$ [numerical; sketch below].

*Proof of the first claim.* $\operatorname{supp}\nu_{\lambda,\beta/2}\subset[0,\infty)$, $\nu_{\lambda,\beta/2}$ is not a single atom and $\int_{[1,\infty)}\tau^{-\beta}d\nu<\infty$ ($\kappa<\beta$), so
Theorem B3 applies. $\square$

*Evidence for the second claim.* [numerical] The root finder returns $\kappa=\beta/2$ to 12 digits for every $\lambda$ and $\beta$
in the table. [sketch] In $u=\log t$, $\nu=e^{\kappa u}\sum_j\delta_{-jL}$, $L=\log\lambda$. Poisson summation gives
$\nu=L^{-1}\sum_nt^{\kappa-1+i\theta_n}dt$, $\theta_n=2\pi n/L$, so formally
$\delta_0=L^{-1}(\lambda^{\beta-\kappa}-1)\sum_n h(\kappa+i\theta_n)$ (symmetric summation, which implements $k(0)=0$). Here
$h(z)=\int_0^\infty u^{z-1}k(u-1)du=C\,\Gamma(z)\Gamma(\beta-z)\sin\pi(z-\frac\beta2)$, $C=\frac{2\cos(\pi\beta/2)\Gamma(1-\beta)}\pi$
(this is $-N(z-1)$ of Lemma 1.1). On the critical line $\operatorname{Re}z=\beta/2$, $\Gamma(z)\Gamma(\beta-z)=|\Gamma(\frac\beta2+i\theta)|^2>0$ and
$\sin\pi(z-\frac\beta2)=i\sinh\pi\theta$. So $h$ is purely imaginary and odd there, and the symmetric sum vanishes. Thus (H1)
failing at an accumulation point produces a hidden boundary term, exactly as for $t_+^{\beta/2-1}dt$ in Proposition `prop:G`.

**Two atoms per period.** [numerical, `code_B/selfsimilar_cells.py`, $\beta=0.5$] Cells $\{(1,1),(a,w)\}$ give atoms at
$\lambda^{-j}$ and $a\lambda^{-j}$ with weights $\lambda^{-j\kappa}$ and $w\lambda^{-j\kappa}$. Continuing the solution of
$W(1)=W(a)=W(\lambda^{-1})$ in $a$, for $\lambda=4$ and $16$: $\kappa$ is smallest at the equally spaced cell $a=\lambda^{-1/2}$, where
it equals $\kappa^*(\lambda^{1/2})$ ($1.2709$ and $1.3041$). It increases as $a$ moves away. The weight $w$ stays positive only
for $a$ between about $\lambda^{-0.65}$ and $\lambda^{-0.35}$ ($\lambda=4$; $\kappa\le1.303$ there), resp. $\lambda^{-0.75}$ and $\lambda^{-0.25}$
($\lambda=16$; $\kappa\le1.357$). All solutions with $w>0$ have $\kappa\in[1.27,1.36]$, above $1+\beta/2=1.25$.

## 5. A Mellin energy obstruction and the growth conjecture

**Lemma 5.0 (renormalized virial identity) [proved].** Let $\nu\ne0$ be $k$-reflectionless with $\operatorname{supp}\nu\subset[0,\infty)$,
$h_R(t)=(R-t)_+$, $H(R)=\int h_Rd\nu$. There is a constant $\gamma_*$ such that for all $R>1$
$$\gamma_*+\int_{[1,2R)}\tau^{-\beta}d\nu=\frac{D(R)+E(R)}{H(R)},\quad D(R)=\tfrac12\iint_{[0,2R)^2}|t-\tau|^{-\beta}|h_R(t)-h_R(\tau)|\,d\nu d\nu,$$
$$E(R)=\int_{[2R,\infty)}\int_{[0,R)}\big[(\tau-t)^{-\beta}-\tau^{-\beta}\big](R-t)\,d\nu(t)d\nu(\tau)\ \ (\text{both}\ \ge0).$$
*Proof.* For $J=(-1,2R)$ and $g\in\operatorname{Lip}_0$ supported in $[0,R]$, put
$Q_J(g)=\iint_{J\times J}k(t-\tau)[g(\tau)-g(t)]+2\int_{\tau\ge2R}\int[(\tau-t)^{-\beta}-\tau^{-\beta}]g(t)\,d\nu(t)d\nu(\tau)$. This converges absolutely,
and \eqref{eq:local1} gives $Q_J(g)=2\ell_\nu(g)=0$ when $\int g\,d\nu=0$ (the subtracted $\tau^{-\beta}$ integrates to $0$). As in Step 3 of
B3, $Q_J(g)=\gamma_J\int g\,d\nu$. Enlarging $J$ to $(-1,2R')$ changes $Q_J(g)$ by $2\int g\,d\nu\int_{[2R,2R')}\tau^{-\beta}d\nu$, so
$\gamma_J-2\int_{[1,2R)}\tau^{-\beta}d\nu$ does not depend on $R$. Finally $Q_J(h_R)=2D(R)+2E(R)$, by the sign computation of Step 4 of B3. $\square$

For $t_+^{\beta/2}dt$ both sides are $\asymp R^{1-\beta/2}$, so order-of-magnitude arguments cannot exclude growth below $R^{1+\beta/2}$.
The obstruction below is finer.

**Self-similar measures.** Let $\nu\ne0$ on $(0,\infty)$ satisfy $(S_\lambda)_\#\nu=\lambda^{-\kappa}\nu$, $\beta<\kappa<1+\beta$. Equivalently,
$\nu$ is the image of $e^{\kappa u}P(du)$ under $u\mapsto e^u$, where $P\ge0$ is $L$-periodic, $L=\log\lambda$. Let
$p_n=L^{-1}\int_{[0,L)}e^{-i\theta_nu}dP(u)$ with $\theta_n=2\pi n/L$, so $p_0>0$ and $|p_n|\le p_0$. By Lemma 4.1 (its proof uses only
self-similarity), $W(\lambda t)-\lambda^{\kappa-\beta}W(t)$ is a constant $A$. Hence $W(e^u)=c_0+e^{(\kappa-\beta)u}\Phi(u)$ with
$c_0=A/(1-\lambda^{\kappa-\beta})$ and $\Phi$ $L$-periodic. Reflectionless (with (H1)) $\iff$ $\Phi=0$ $P$-a.e., because
$e^{(\kappa-\beta)u}\Phi(u)$ must take the same value at $u$ and $u+L$. For the single mode $t^{\kappa-1+i\theta}dt$, Lemma 1.1 continued to complex
$\gamma$ gives the field $-h(\kappa+i\theta)t^{\kappa-\beta+i\theta}+\mathrm{const}$. So formally $\Phi_n=-h(\kappa+i\theta_n)p_n$ and
$$\int_{[0,L)}\Phi\,dP=-L\sum_nh(\kappa+i\theta_n)|p_n|^2=-L\Big[h(\kappa)p_0^2+2\sum_{n\ge1}\operatorname{Re}h(\kappa+i\theta_n)|p_n|^2\Big].\tag{5.1}$$

**Proposition 5.1 [sketch + numerical].** No $(\lambda,\kappa)$-self-similar measure with $\beta<\kappa<1+\beta/2$ is $k$-reflectionless.

*Argument.* For $\kappa\in(\beta,1+\beta/2)$: $h(\kappa)<0$ ($\Gamma(\beta-\kappa)<0$, $\sin\pi(\kappa-\frac\beta2)>0$), and
$\operatorname{Re}h(\kappa+i\theta)<0$ for all real $\theta$ (see below). Then the right side of (5.1) is $>0$, while reflectionlessness
forces the left side to be $0$. *Gaps:* (a) the sign of $\operatorname{Re}h$ for all $\theta$ is proved only at $\theta=0$ and
asymptotically; (b) (5.1) is not justified in the renormalized regime $\kappa>\beta$, nor for $P$ with atoms, where symmetric
summation of the odd, purely imaginary leading part of $h$ should implement $k(0)=0$. The real part converges absolutely for
bounded $|p_n|$, since $\operatorname{Re}h=O(|\theta|^{\beta-2})$.

*Sign of the symbol.* Write $w=z-\frac\beta2$ and $G(x)=\Gamma(x+\frac\beta2)/\Gamma(x)$. Using
$\sin\pi w=\pi/(\Gamma(w)\Gamma(1-w))$, $h(z)=-C\pi\,G(w)G(1-w)/(w-\frac\beta2)$ (checked numerically to $10^{-17}$). $G$ is a complete
Bernstein function: $G(x)=x\int_0^\infty e^{-xt}m(t)dt=\int_0^\infty(1-e^{-xt})(-m'(t))dt$ with $m(t)=(e^t-1)^{-\beta/2}/\Gamma(1-\frac\beta2)$
completely monotone, so $0<\arg G(\zeta)<\arg\zeta$ for $\operatorname{Im}\zeta>0$. With $\arg(w-\frac\beta2)>\arg w$ this puts
$\arg[G(w)G(1-w)/(w-\frac\beta2)]$ in $(-\pi,0)$ for $\theta>0$, i.e. $\operatorname{Im}h>0$ on the upper half of the line, but it does
not give the sign of $\operatorname{Re}h$ (the bound is not sharp enough near $\theta=\infty$, where the argument tends to $-\pi/2$). Stirling gives
$h(\kappa+i\theta)=iC\pi\,\theta^{\beta-1}-C\pi(1-\beta)(\kappa-\frac\beta2)\theta^{\beta-2}+O(\theta^{\beta-3})$ as $\theta\to+\infty$ [sketch]. So
$\operatorname{Re}h<0$ for large $\theta$ whenever $\kappa>\beta/2$. [numerical] `code_B/mellin_sign_dense.py`: for
$\beta\in\{0.05,0.10,\dots,0.95\}$, 39 values of $\kappa$ in $(\beta,1+\frac\beta2)$ and $\theta\in\{0\}\cup[10^{-3},10^4]$ (141 log-spaced points),
$\max\operatorname{Re}h/|h|<0$ (worst $-2.4\cdot10^{-6}$, attained at $\theta=10^4$ and matching the asymptotic term to 8 digits).
`code_B/mellin_sign.py` shows the sign pattern on vertical lines: $\operatorname{Re}h\equiv0$ for $\kappa=\beta/2$; sign change for
$\kappa\in(\beta/2,\beta)$ (excluded anyway by B3); negative for $\kappa\in(\beta,1+\beta/2)$; zero at $\theta=0$ for $\kappa=1+\beta/2$;
positive near $\theta=0$ and negative for large $\theta$ when $\kappa\in(1+\beta/2,1+\beta)$, where the atomic examples of B4 live.

So, among self-similar measures, the exponents that occur are $\kappa=1+\beta/2$ ($t_+^{\beta/2}$) and $\kappa^*(\lambda)\in(1+\frac\beta2,1+\beta)$
(B4); $\kappa<\beta$ is excluded by B3, $(\beta,1+\beta/2)$ by Proposition 5.1 (sketch), and $\kappa=\beta$ (pole of $h$) is not covered.

**Conjecture B6.** Let $\nu\ne0$ be $k$-reflectionless with $\operatorname{supp}\nu\subset[0,\infty)$. If $\nu([0,R])=o(R^{1+\beta/2})$ as
$R\to\infty$, then $\nu=c\,\delta_p$. (Stronger question: is $\liminf_{R\to\infty}R^{-1-\beta/2}\nu([0,R])>0$ for every such $\nu$ that is not an
atom?) Evidence: B3 (growth up to about $R^\beta$); the self-similar classification above; the two-atom cells of §4; the
non-self-similar examples B1 and B2, which grow like $R^{1+\beta/2}$. A proof would likely need a Mellin-type energy inequality
for general measures, such as a non-periodic analogue of (5.1) with test weights $t^{\beta-2\kappa}$, and not only the
monotone test functions of B3.

## 6. Full support without periodicity (Problem `prob:full`)

**Proposition B7 [proved, using Fall's theorem].** Let $\nu$ be a locally finite measure on $\mathbb R$ with restricted growth.
Then Lebesgue-a.e. point is admissible. If $W_\nu=c$ Lebesgue-a.e., then $\nu=c'm_1$ for some $c'\ge0$. In particular, if $\nu$ is
$k$-reflectionless, satisfies (H1) and $m_1\ll\nu$, then $\nu$ is a multiple of $m_1$. This removes the periodicity hypothesis
of Proposition `prop:H`, and answers Problem `prob:full` for measures satisfying (H1) with $m_1\ll\nu$.

*Proof.* Admissibility: $\int_I\int_{|\tau-t|<1}|t-\tau|^{-\beta}d\nu(\tau)dt\le\frac2{1-\beta}\nu(I+[-1,1])$ by Tonelli. Let
$\psi\in C_c^\infty(\mathbb R)$, $\operatorname{supp}\psi\subset[-A,A]$. Then $\int W_\nu\psi'dt=c\int\psi'=0$. Fubini applies: for
$|\tau|\le2A+2$, $\int|k(t-\tau)||\psi'(t)|dt\le\|\psi'\|_\infty\int_{-A}^A|t|^{-\beta}dt=\frac{2\|\psi'\|_\infty A^{1-\beta}}{1-\beta}$ and $|k(-\tau)\mathbf 1_{|\tau|>1}|\le1$; for $|\tau|>2A+2$,
$|k(t-\tau)-k(-\tau)|\le\beta A(|\tau|/2)^{-1-\beta}$, which is $\nu$-integrable. Since $\int\psi'=0$, this gives $\int\Psi\,d\nu=0$ with
$\Psi(\tau)=\int k(u)\psi'(\tau+u)du$. Integrate by parts on $\{|u|>\varepsilon\}$; the boundary terms are $O(\varepsilon^{1-\beta})$ and vanish at
infinity, and $k'(u)=-\beta|u|^{-1-\beta}$. So
$$\Psi(\tau)=\beta\int\big(\psi(\tau+u)-\psi(\tau)\big)|u|^{-1-\beta}du=-\tfrac\beta{C_{1,\beta/2}}(-\Delta)^{\beta/2}\psi(\tau),$$
in the normalization of Fall. Hence $\int(-\Delta)^{\beta/2}\psi\,d\nu=0$ for all $\psi\in C_c^\infty$. Let $u_\varepsilon=\nu*\eta_\varepsilon$ with a standard
mollifier ($\varepsilon\le1$). Then $u_\varepsilon\in C^\infty$, and $\int u_\varepsilon(1+|x|)^{-1-\beta}dx\le C\int(1+|\tau|)^{-1-\beta}d\nu<\infty$, i.e.
$u_\varepsilon\in L^1_{\beta/2}$. By Fubini and translation invariance,
$\int u_\varepsilon(-\Delta)^{\beta/2}\psi\,dx=\int(-\Delta)^{\beta/2}(\psi*\tilde\eta_\varepsilon)d\nu=0$, using $|(-\Delta)^{\beta/2}\psi(x)|\le C(1+|x|)^{-1-\beta}$. So
$(-\Delta)^{\beta/2}u_\varepsilon=0$ in $\mathcal D'(\mathbb R)$. By M. M. Fall, *Entire $s$-harmonic functions are affine*, Proc. AMS 144
(2016) 2587–2592, Theorem 1.1 ($u\in L^1_s(\mathbb R^N)$ and $(-\Delta)^su=0$ in $\mathcal D'$ imply $u$ affine, constant if $s\le\frac12$; here $N=1$,
$s=\beta/2$), $u_\varepsilon\equiv c_\varepsilon$. Since $u_\varepsilon dx\to\nu$ vaguely, $c_\varepsilon\to c'$ and $\nu=c'm_1$. If $\nu$ is reflectionless with (H1),
$W_\nu=c$ $\nu$-a.e. (Lemma `lem:pointwise`), hence Lebesgue-a.e. when $m_1\ll\nu$. $\square$

What remains of `prob:full`: measures of full support for which the exceptional set $\{W_\nu\ne c\}$ is $\nu$-null but not
Lebesgue-null, e.g. singular measures of full support, or measures without (H1). The lattice $\sum\delta_m$ (field constant on
the support, not Lebesgue-a.e.) shows that the hypothesis $m_1\ll\nu$ cannot simply be dropped from the method.

## 7. Further remarks

(a) *Problem `prob:gaps`.* B2 shows that "an atom at $a$ or at $b$" cannot be strengthened to "atoms at both endpoints": the
gap $(-1,0)$ of $\nu_{\rm mix}$ has an atom at $-1$ and a regular edge at $0$. In all known examples, gap endpoints are atoms or
regular edges $\asymp{\rm dist}^{\beta/2}$. Singular edges $\asymp{\rm dist}^{\beta/2-1}$ carry the boundary defect $\Theta$ of Proposition
`prop:G`. No new general result on `prob:gaps`.

(b) *Half-line measures that charge every interval of $(0,\infty)$ [conditional + sketch].* Let $\nu$ be $k$-reflectionless with
(H1), $\operatorname{supp}\nu=[0,\infty)$ and $m_1|_{(0,\infty)}\ll\nu$. The computation of §6 with $\psi\in C_c^\infty((0,\infty))$ gives
$(-\Delta)^{\beta/2}\nu=0$ in $\mathcal D'((0,\infty))$, with $\nu=0$ on $(-\infty,0)$. Suppose the Martin representation holds for nonnegative
solutions of this kind (Martin boundary $\{0,\infty\}$, kernels $x_+^{\beta/2-1}$ and $x_+^{\beta/2}$). We did not verify that the
literature covers solutions that are a priori only measures. Then $\nu=(c_1t_+^{\beta/2-1}+c_2t_+^{\beta/2})dt$. A boundary computation
as in Proposition `prop:G` should force $c_1=0$ [sketch; the cross term between the two parts has not been computed]. That
would make $t_+^{\beta/2}dt$ the unique such measure up to multiples.

## 8. Openness re-check (2026-12-09)

Searches (web): "reflectionless measures Riesz transform s in (d−1,d) half-space 2026"; "Jaye Nazarov Reguera Tolsa
reflectionless citing 2026" (source of P111: arXiv:1602.02821, Memoirs AMS 266 (2020) no. 1293); "reflectionless measure
half-space density fractional Riesz transform codimension smaller than one December 2026"; "reflectionless parallel
hyperplanes self-similar Riesz kernel one-dimensional 2026". Findings: no work dated after 2026-12-06 on reflectionless
measures for $s\in(d-1,d)$, on one-sided/half-space supports, or citing the source with such results. The 2026 items found
concern integer-dimensional Riesz transforms: an ICM 2026 survey (arXiv:2607.16457, Question 4.10) and arXiv:2609.32179
(rigidity for Lipschitz graphs). Consistency with the literature: the Jaye–Nazarov nonexistence results for $s\in(d-1,d)$
(arXiv:1309.6661 Prop. 1.3; JEMS paper Prop. 3.3) concern nice measures with upper $s$-growth bounds. The examples here
violate these bounds: for the half-space measure, $\mu(B(x,r))\asymp r^{d+\beta/2}$ for large $r$, and $d+\beta/2>s$. They live in the
restricted-growth class of the final paper, so there is no conflict. Grepping the downloaded texts of these papers for
half-space or one-sided examples found nothing relevant. Status of `prob:halfline` as posed: answered (negatively) here;
the growth-threshold refinement (Conjecture B6) is open.

## Claims ledger (version 2)

| id | claim | tag | where |
|---|---|---|---|
| B1 | $t_+^{\beta/2}dt$ is $k$-reflectionless; $(x_d)_+^{(s-d+1)/2}dm_d$ reflectionless for $R^s$; Problem `prob:halfline`: NO | [proved] | §1 |
| B1u | among $t_+^\gamma$, $-1<\gamma<\beta$, only $\gamma=\beta/2$ is reflectionless | [proved] for $\gamma>\frac\beta2-1$, $\gamma\ne\beta-1$, and $\gamma=\frac\beta2-1$; [sketch] otherwise | §1 |
| L2.1 | screening identity $c_\beta\int_0^\infty k(t-\tau)\tau^{\beta/2}(1+\tau)^{-1}d\tau=-(1+t)^{-\beta}$ | [proved] | §2 |
| B2 | $\delta_{-1}+c_\beta t_+^{\beta/2}(\frac1{1+t}+\frac{2-\beta}{2\beta})dt$ reflectionless; Problem `prob:mixed`: YES | [proved] | §2 |
| B3 | half-line + $\int^\infty\tau^{-\beta}d\nu<\infty$ $\Rightarrow$ single atom | [proved] | §3 |
| L4.1, P4.2 | scaling of field differences; $\nu_{\lambda,\kappa}$ ($\kappa>\beta/2$) reflectionless iff $\delta_0(\lambda,\kappa)=0$ | [proved] | §4 |
| B4 | for every $\lambda>1$ some $\kappa\in[\beta,1+\beta)$ makes $\nu_{\lambda,\kappa}$ reflectionless (purely atomic half-line examples; hyperplane families in $\mathbb R^d$) | [proved] | §4 |
| N4 | $\kappa^*(\lambda)$ unique in $(\beta/2,1+\beta)$, lies in $(1+\frac\beta2,1+\beta)$, increasing in $\lambda$; independent check $10^{-28}$ | [numerical] | `code_B/selfsimilar.py`, `selfsimilar_cells.py` |
| P4.4 | $\nu_{\lambda,\beta/2}$ is not reflectionless | [proved] (via B3) | §4 |
| P4.4' | field of $\nu_{\lambda,\beta/2}$ is equal at all atoms | [numerical] + [sketch] (Poisson summation, critical line) | §4 |
| N4'' | two atoms per period: $\kappa\ge\kappa^*(\lambda^{1/2})>1+\beta/2$ along the positive-weight family | [numerical] | §4 |
| L5.0 | renormalized virial identity | [proved] | §5 |
| P5.1 | self-similar with $\kappa\in(\beta,1+\beta/2)$ not reflectionless | [sketch] (gaps (a),(b)) + [numerical] sign of $\operatorname{Re}h$ | §5, `code_B/mellin_sign*.py` |
| B6 | half-line, $\nu([0,R])=o(R^{1+\beta/2})$ $\Rightarrow$ single atom | [conjecture] | §5 |
| B7 | $W_\nu=c$ Lebesgue-a.e. $\Rightarrow\nu=c'm_1$; `prob:full` under (H1) and $m_1\ll\nu$ | [proved] (cites Fall 2016, Thm 1.1) | §6 |
| R7b | half-line, $m_1|_{(0,\infty)}\ll\nu$ $\Rightarrow$ $\nu=c\,t_+^{\beta/2}dt$ | [conditional on Martin representation] + [sketch] | §7 |
| N1 | identities of §§1–2 to 40 digits, $\beta\in\{0.3,0.5,0.8,0.95\}$ | [numerical] | `code_B/check_regular_halfline.py` |
| O | no post-2026-12-06 work found; examples consistent with Jaye–Nazarov (they violate $s$-growth) | [search] | §8 |

Code outputs are saved next to the scripts (`*.out`).

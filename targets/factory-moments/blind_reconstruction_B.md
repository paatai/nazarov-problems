# Blind reconstruction B — target `factory-moments`, claims I1–I6 (level 1: statements only)

Curated by Paata Ivanisvili. Role: blind reconstructor, level 1 (statements only; no proofs, no hints).
Read: `problems/N186-bernoulli-factories-with-a-finite-th-moment-of-t/problem.tex`, `targets/factory-moments/NOTE.md`,
`targets/factory-moments/constructor_A.md`, `targets/factory-moments/blind_reconstruction.md`. (`data/src/P047/` is not present in
this checkout.) **Not opened:** `constructor_B.md`, `audit_hostile_B.md`, `code_hostile_B/`, any file whose name contains
`constructor_B`, `constructor_C` or `audit_hostile_B`; also not opened, being outside the allowed list: `AUDIT.md`, `audit_hostile.md`,
`code_A/`, `code_blind/`, `code_hostile/`. No git write command was run. Outputs: this file and `code_blind_B/`.

## Verdicts (summary; proofs in §§1–6, numerics in §7)

| claim | verdict | what is proved (constants not optimised) | key idea |
|---|---|---|---|
| I1 tilt inequality | **VALID** | as stated, and the sharper $\lvert\int f(x_v)d\mu-f(x_0)\rvert\le\mathbf E_{x_0}[1-e^{-N\sigma^2/8}]$ | exponential tilting: $dP_{x_v}/dP_{x_0}=e^{vS_N-N\Lambda(v)}$ on $\mathcal G_N$; the $\mu$-mixture $M$ has $\mathbf EM=1$ and $M\ge e^{-N\sigma^2/8}$ (Jensen + Hoeffding's lemma) |
| I2 | **VALID** | $C=5/2$; even $e(f;x_0;\sigma)\le\frac52\mathbf E_{x_0}\min\{1,N\sigma^2/8\}$ | I1 for two-point $\mu$ gives a slope-comparison inequality; take $a=F(\sigma)/\sigma$ |
| I3 | **VALID** | $C_\alpha=\frac52\bigl(\frac{2^\alpha}{2^\alpha-1}+\frac1{8(1-2^{\alpha-1})}\bigr)$, even without the "$1+$" | I2 with $n=2^j$, $\sigma^2=2^{-j}$; two geometric sums ($\alpha<1$ used only here) |
| I4 | **VALID** | both cusps (odd one for $2\alpha\ne1$): every factory has $\mathbf E_{1/2}N^\alpha=\infty$ | $e(f;\tfrac12;\sigma)\gtrsim\sigma^{2\alpha}$ via $x_v-\frac12=\frac12\tanh\frac v2$; then I3 |
| I5 (a), (b) | **VALID** | explicit bound $R(\alpha,\min\{p,1-p\},S)$ | slope control $\lvert a_{j+1}-a_j\rvert\le5\cdot2^{j/2}\varepsilon_j$ + conversion lemma $e_n(f;p)\le16\varepsilon+(4+8\lvert a\rvert)/(m^2n)$ |
| I6 | **VALID** | $C=1/4$: $\mathrm{Lip}(\Phi')\le K/4$ | I1 with $\mu=\frac12(\delta_h+\delta_{-h})$: $\lvert\Delta^2_h\Phi\rvert\le Kh^2/4$; then $\frac K8\theta^2\pm\Phi$ are convex |

No statement had to be changed. The numerical checks in `code_blind_B/` found no counterexample to any step (§7).

---

## 0. Model, notation, elementary facts

**Factories (formalisation used throughout).** On a probability space carry $X=(X_i)_{i\ge1}$ i.i.d. Bernoulli$(p)$ (the $p$-coin)
and an independent random element $U$ (auxiliary randomness, e.g. a sequence of fair coins) whose law $\nu$ does not depend on $p$;
$P_p$, $\mathbf E_p$ denote the resulting law. Let $\mathcal G_k:=\sigma(U,X_1,\dots,X_k)$. A *factory for $f$* is a pair $(N,Y)$: $N$ a
$(\mathcal G_k)$-stopping time with $P_p(N<\infty)=1$ for every $p\in(0,1)$, and $Y\in\{0,1\}$ a $\mathcal G_N$-measurable output with
$P_p(Y=1)=f(p)$ for every $p\in(0,1)$. This covers HNP's model ($U$ = the fair-coin sequence; revealing all of $U$ at time $0$ only
enlarges the filtration, and $N$ = number of rounds = number of $p$-tosses). It also covers any sequential auxiliary randomness whose
conditional law given the past does not depend on $p$, because such randomness can be realised as a measurable function of the past
and of independent uniforms. The values $f(0),f(1)$ are never used except through $0<f<1$.

**Notation.** $S_k:=X_1+\dots+X_k$. For $x_0\in(0,1)$: $\Lambda(v):=\log(1-x_0+x_0e^v)$; $x_v$ the logistic shift, so
$\operatorname{logit}x_v=\operatorname{logit}x_0+v$ and $\Lambda'(v)=x_v$, $\Lambda''(v)=x_v(1-x_v)\in(0,\frac14]$. $F(v):=f(x_v)-f(x_0)$, so
$F(0)=0$ and $\lvert F\rvert<1$. $\varphi_\sigma(a):=\sup_v\lvert F(v)-av\rvert/(1+v^2/\sigma^2)$ and $e(\sigma)=e(f;x_0;\sigma)=\inf_a\varphi_\sigma(a)$.

**(0.1) Likelihood ratio.** $x_v/x_0=e^{v}/(x_0e^v+1-x_0)=e^{v-\Lambda(v)}$ and $(1-x_v)/(1-x_0)=e^{-\Lambda(v)}$. Under $P_p$ the law of
$(U,X_1,\dots,X_k)$ has density $\prod_{i\le k}p^{X_i}(1-p)^{1-X_i}$ with respect to $\nu\otimes(\text{counting})^{\otimes k}$, hence on $\mathcal G_k$
$$\frac{dP_{x_v}}{dP_{x_0}}\Big|_{\mathcal G_k}=L_v(k):=\exp\bigl(vS_k-k\Lambda(v)\bigr).$$

**(0.2) Hoeffding's lemma (with proof).** $x_0v\le\Lambda(v)\le x_0v+v^2/8$ for all $v\in\mathbb R$. *Proof.* $\psi(v):=\Lambda(v)-x_0v$ has
$\psi(0)=\psi'(0)=0$ and $0\le\psi''=x_v(1-x_v)\le\frac14$; integrate twice. $\square$

**(0.3) Facts on $e(\sigma)$.** (i) $\varphi_\sigma$ is convex, $\frac\sigma2$-Lipschitz (as $\sup_v\lvert v\rvert/(1+v^2/\sigma^2)=\sigma/2$) and coercive
($\varphi_\sigma(a)\ge(\lvert a\rvert\sigma-1)/2$, from $v=\pm\sigma$), so the infimum is attained. (ii) $e(\sigma)\le\varphi_\sigma(0)<1$.
(iii) $\sigma\mapsto e(\sigma)$ is nondecreasing, because the weight $(1+v^2/\sigma^2)^{-1}$ increases with $\sigma$.

**(0.4) $f$ is continuous on $(0,1)$** (used only optionally in §6). $P_p(N=k,Y=1)$ and $P_p(N=k,Y=0)$ are polynomials in $p$ (integrate the
$\mathcal G_k$-measurable indicators against the density in (0.1)). Hence $f=\sum_kP_p(N=k,Y=1)$ and, since $P_p(N<\infty)=1$,
$1-f=\sum_kP_p(N=k,Y=0)$ are both increasing limits of continuous functions, so both are lower semicontinuous, and $f$ is continuous.

---

## 1. I1 — VALID

**Theorem 1.** Let $(N,Y)$ be a factory for $f$, $x_0\in(0,1)$, and $\mu$ a probability measure on $\mathbb R$ with $\int v\,d\mu=0$ and
$\int v^2d\mu=\sigma^2<\infty$. Put $M:=\int L_v(N)\,d\mu(v)\in[0,\infty]$. Then

1. $\int f(x_v)\,d\mu(v)-f(x_0)=\mathbf E_{x_0}[Y(M-1)]$ and $\mathbf E_{x_0}M=1$;
2. $\bigl\lvert\int f(x_v)\,d\mu(v)-f(x_0)\bigr\rvert\le\mathbf E_{x_0}[(1-M)_+]\le\mathbf E_{x_0}[1-e^{-N\sigma^2/8}]\le\mathbf E_{x_0}\min\{1,N\sigma^2/8\}$;
3. for every $n\ge0$: $\bigl\lvert\int f(x_v)\,d\mu(v)-f(x_0)\bigr\rvert\le P_{x_0}(N>n)+\frac{\sigma^2}8\mathbf E_{x_0}[N\mathbf 1\{N\le n\}]$.

*Proof.* *Step 1 (change of measure along $N$).* Let $A\in\mathcal G_N$. For each $k$, $A\cap\{N=k\}\in\mathcal G_k$, so by (0.1)
$P_{x_v}(A\cap\{N=k\})=\mathbf E_{x_0}[\mathbf 1_A\mathbf 1\{N=k\}L_v(k)]$. Summing over $k$ and using $P_{x_v}(N<\infty)=P_{x_0}(N<\infty)=1$ gives
$P_{x_v}(A)=\mathbf E_{x_0}[\mathbf 1_AL_v(N)]$. With $A=\{Y=1\}$ this is $f(x_v)=\mathbf E_{x_0}[YL_v(N)]$, and with $A=\Omega$ it is
$\mathbf E_{x_0}L_v(N)=1$. The map $(v,\omega)\mapsto L_v(N(\omega))\ge0$ is jointly measurable (continuous in $v$, measurable on each
$\{N=k\}$), so Tonelli gives $\int f(x_v)\,d\mu=\mathbf E_{x_0}[YM]$ and $\mathbf E_{x_0}M=1$; in particular $M<\infty$ a.s. Subtracting
$f(x_0)=\mathbf E_{x_0}Y$ proves 1.

*Step 2.* Since $\mathbf E[M-1]=0$ we have $\mathbf E(M-1)_+=\mathbf E(1-M)_+<\infty$. Because $0\le Y\le1$:
$\mathbf E[Y(M-1)]=\mathbf E[(1-Y)(1-M)]\le\mathbf E[(1-Y)(1-M)_+]\le\mathbf E(1-M)_+$, and
$\mathbf E[Y(M-1)]\ge-\mathbf E[Y(1-M)_+]\ge-\mathbf E(1-M)_+$. This is the first inequality in 2.

*Step 3.* On $\{N=k\}$ put $g(v):=vS_k-k\Lambda(v)$. By (0.2), $\lvert g(v)\rvert\le k\lvert v\rvert+k(\lvert v\rvert+v^2/8)$, which is $\mu$-integrable.
Jensen's inequality for $\exp$ gives $M=\int e^{g}d\mu\ge\exp(\int g\,d\mu)=\exp(-k\int\Lambda\,d\mu)\ge\exp(-k\sigma^2/8)$, using $\int v\,d\mu=0$ and
$\Lambda(v)\le x_0v+v^2/8$. Hence $(1-M)_+\le1-e^{-N\sigma^2/8}\le\min\{1,N\sigma^2/8\}$, proving 2. For 3, bound $\min\{1,N\sigma^2/8\}$ by $1$ on
$\{N>n\}$ and by $N\sigma^2/8$ on $\{N\le n\}$. $\square$

*Remarks.* (1) The step $\lvert\mathbf E\,Y(M-1)\rvert\le\mathbf E(1-M)_+$ is attained when $Y=\mathbf 1\{M>1\}$ (numerically, ratio $1.0000$, §7).
(2) "$N$ a.s. finite under every $P_p$" is used exactly once: to get $\mathbf E_{x_0}L_v(N)=1$, i.e. $\mathbf EM=1$. Nothing about $f$ beyond
$0\le Y\le1$ is used.

---

## 2. I2 — VALID with $C=5/2$

**Lemma 2.1 (two-point form).** For a factory, $x_0$, and $s,t>0$, let $G(V):=\mathbf E_{x_0}\min\{1,NV/8\}$. Then
$\lvert tF(-s)+sF(t)\rvert\le(s+t)\,G(st)$. With $u(t):=F(t)/t$ and $w(s):=-F(-s)/s$ this says
$$\lvert u(t)-w(s)\rvert\le\frac{s+t}{st}\,G(st).\tag{2.1}$$
*Proof.* Apply Theorem 1(2) to $\mu=\frac t{s+t}\delta_{-s}+\frac s{s+t}\delta_t$, which has mean $0$ and variance $st$, and divide by $st$. $\square$

$G$ is nondecreasing and concave with $G(0)=0$, hence $G(\lambda V)\le\max\{1,\lambda\}G(V)$ for $\lambda>0$.

**Theorem 2.** $e(f;x_0;\sigma)\le\frac52G(\sigma^2)$. Consequently, for every $n\ge0$,
$e(f;x_0;\sigma)\le\frac52\bigl[P_{x_0}(N>n)+\frac{\sigma^2}8\mathbf E_{x_0}[N\mathbf 1\{N\le n\}]\bigr]\le\frac52\bigl[P_{x_0}(N>n)+\sigma^2\mathbf E_{x_0}[N\mathbf 1\{N\le n\}]\bigr]$.

*Proof.* Take $a:=u(\sigma)$. By (2.1) at $(s,t)=(\sigma,\sigma)$, $\lvert u(\sigma)-w(\sigma)\rvert\le\frac2\sigma G(\sigma^2)$.
*$v=t>0$*, $x:=t/\sigma$: by (2.1) at $(\sigma,t)$,
$\lvert F(t)-at\rvert\le t\lvert u(t)-w(\sigma)\rvert+t\lvert w(\sigma)-u(\sigma)\rvert\le(1+x)G(\sigma t)+2xG(\sigma^2)\le[(1+x)\max\{1,x\}+2x]\,G(\sigma^2)$.
For $x\le1$ this is $(1+3x)G\le\frac52(1+x^2)G$; for $x\ge1$ it is $(x^2+3x)G\le\frac52(1+x^2)G$. Both hold because the quadratics
$\frac52x^2-3x+\frac32$ and $\frac32x^2-3x+\frac52$ have negative discriminants.
*$v=-s<0$*, $x:=s/\sigma$: by (2.1) at $(s,\sigma)$, $\lvert F(-s)+as\rvert=s\lvert u(\sigma)-w(s)\rvert\le(1+x)\max\{1,x\}G(\sigma^2)\le\frac52(1+x^2)G(\sigma^2)$.
*$v=0$*: trivial. Hence $\varphi_\sigma(a)\le\frac52G(\sigma^2)$. The consequence follows from
$\min\{1,N\sigma^2/8\}\le\mathbf 1\{N>n\}+\frac{\sigma^2}8N\mathbf 1\{N\le n\}$. $\square$

---

## 3. I3 — VALID

**Theorem 3.** Let $0<\alpha<1$ and $C_\alpha:=\frac52\bigl(\frac{2^\alpha}{2^\alpha-1}+\frac1{8(1-2^{\alpha-1})}\bigr)$. For every factory and every $x_0\in(0,1)$,
$$\sum_{j\ge0}2^{j\alpha}e(f;x_0;2^{-j/2})\le C_\alpha\,\mathbf E_{x_0}N^\alpha\ (\le C_\alpha(1+\mathbf E_{x_0}N^\alpha)).$$
*Proof.* Theorem 2 with $\sigma=2^{-j/2}$ and $n=2^j$ gives $e_j\le\frac52[P(N>2^j)+\frac18 2^{-j}\mathbf E(N;N\le2^j)]$. By Tonelli it suffices to bound
two sums pointwise in $N$. (i) $\sum_{j\ge0:2^j<N}2^{j\alpha}\le\frac{2^\alpha}{2^\alpha-1}2^{J\alpha}<\frac{2^\alpha}{2^\alpha-1}N^\alpha$, where $J$ is the last index, so $2^J<N$.
(ii) For $N\ge1$: $N\sum_{j\ge0:2^j\ge N}2^{-j(1-\alpha)}\le N\frac{2^{-j_0(1-\alpha)}}{1-2^{\alpha-1}}\le\frac{N^\alpha}{1-2^{\alpha-1}}$, where $j_0$ is the first index, so $2^{j_0}\ge N$.
This geometric sum converges because $\alpha<1$. For $N=0$ both sums vanish. Take expectations. $\square$

*Remarks.* (1) $\alpha<1$ is used only in (ii). For $\alpha\ge1$ the sum $\sum_j2^{j(\alpha-1)}\mathbf E(N;N\le2^j)$ diverges whenever $P(N\ge1)>0$,
so this route gives nothing at $\alpha\ge1$. (2) A weaker but handy consequence: if $\mathbf E_{x_0}N^\alpha<\infty$ ($0<\alpha<1$), then
$e(f;x_0;n^{-1/2})=o(n^{-\alpha})$. Indeed $n^\alpha P(N>n)\le\mathbf E[N^\alpha;N>n]\to0$, and
$n^{\alpha-1}\mathbf E[N;N\le n]=\mathbf E[N^\alpha(N/n)^{1-\alpha};N\le n]\to0$ by dominated convergence.

---

## 4. I4 — VALID

At $x_0=\frac12$: $x_v-\frac12=\frac12\tanh\frac v2$. Let $0<\alpha<1$ and $0<c<2^{2\alpha-1}$; then $c2^{-2\alpha}<\frac12$, so both cusps take values in
$(0,1)$.

**Lemma 4.1.** For any $F$ and $\sigma>0$: (a) $e(\sigma)\ge\frac14\lvert F(\sigma)+F(-\sigma)\rvert$; in particular $e(\sigma)\ge\frac12\lvert F(\sigma)\rvert$ if $F$
is even. (b) $e(\sigma)\ge\frac19\lvert F(2\sigma)-2F(\sigma)\rvert$.
*Proof.* Fix $a$ and $E:=\varphi_\sigma(a)$. (a) $\lvert F(\sigma)-a\sigma\rvert\le2E$ and $\lvert F(-\sigma)+a\sigma\rvert\le2E$; add. (b) $\lvert F(\sigma)-a\sigma\rvert\le2E$ and
$\lvert F(2\sigma)-2a\sigma\rvert\le5E$, so $\lvert F(2\sigma)-2F(\sigma)\rvert\le5E+2\cdot2E$. $\square$

*Even cusp* $f_0=\frac12+c\lvert x-\frac12\rvert^{2\alpha}$: $F(v)=c\,(\frac12\tanh\frac{\lvert v\rvert}2)^{2\alpha}$ is even. $\tanh$ is concave on $[0,\infty)$ with $\tanh0=0$, so
$\tanh x/x$ is nonincreasing and $\tanh\frac\sigma2\ge\sigma\tanh\frac12\ge0.46\,\sigma$ for $0<\sigma\le1$. Hence, for $j\ge0$,
$$e(f_0;\tfrac12;2^{-j/2})\ge\tfrac12F(2^{-j/2})\ge\tfrac c2(0.23)^{2\alpha}2^{-j\alpha},$$
so $\sum_j2^{j\alpha}e(f_0;\frac12;2^{-j/2})=\infty$, and by Theorem 3 $\mathbf E_{1/2}N^\alpha=\infty$ for **every** factory for $f_0$. In particular $f_0$ fails
(P$_\alpha$) (and hence (U$_\alpha$)).

*Odd cusp* $f_1=\frac12+c\lvert x-\frac12\rvert^{2\alpha}\operatorname{sgn}(x-\frac12)$, $2\alpha\ne1$: $F(v)=c\operatorname{sgn}(v)(\frac12\tanh\frac{\lvert v\rvert}2)^{2\alpha}$. With
$\tau(x):=\tanh(x)/x\in[1-x^2/3,1]$ for $0<x\le1$ (from $x-x^3/3\le\tanh x\le x$),
$$F(2\sigma)-2F(\sigma)=c\,2^{-2\alpha}\sigma^{2\alpha}\bigl[\tau(\sigma)^{2\alpha}-2^{1-2\alpha}\tau(\sigma/2)^{2\alpha}\bigr]\qquad(0<\sigma\le1).$$
Since $(1-y)^{\gamma}\ge1-2y$ for $0\le y\le1$, $0<\gamma<2$, we get $\tau(x)^{2\alpha}\in[1-\frac23x^2,1]$. So the bracket equals
$(1-2^{1-2\alpha})+r$ with $\lvert r\rvert\le\frac23\sigma^2(1+2^{1-2\alpha})\le2\sigma^2$. For $\sigma\le\sigma_0:=\min\{1,\frac12\lvert1-2^{1-2\alpha}\rvert^{1/2}\}$ the bracket has modulus
$\ge\frac12\lvert1-2^{1-2\alpha}\rvert>0$, and Lemma 4.1(b) gives
$e(f_1;\frac12;\sigma)\ge\frac c{18}2^{-2\alpha}\lvert1-2^{1-2\alpha}\rvert\sigma^{2\alpha}$. Again $\sum_j2^{j\alpha}e_j=\infty$, and Theorem 3 gives $\mathbf E_{1/2}N^\alpha=\infty$ for every factory for $f_1$.
(For $2\alpha=1$, $f_1$ is affine and has factories with all moments finite, so that exclusion is necessary.) $\square$

*Remarks.* (1) Remark 2 of §3 already suffices: $e(f_0;\frac12;n^{-1/2})\gtrsim n^{-\alpha}$ is incompatible with $o(n^{-\alpha})$. (2) This answers the
question that NOTE (FM9) and constructor_A §5 Remark 3 list as open, namely whether $f_0\in$(P$_\alpha$), negatively for $0<\alpha<1$. It reproves Proposition C
of constructor_A without Lorentz's theorem and without the uniform-tail hypothesis. (3) The same proof works for a cusp at any
$p_0\in(0,1)$ (with $x_0=p_0$): $x_v-p_0=p_0(1-p_0)(e^v-1)/(1+p_0(e^v-1))$, so $\lvert x_v-p_0\rvert\ge\kappa\lvert v\rvert$ for $\lvert v\rvert\le1$ with
$\kappa=p_0(1-p_0)/e^2$. Then $F(v)=c\lvert x_v-p_0\rvert^{2\alpha}\ge0$ has $F(\pm\sigma)\ge c(\kappa\sigma)^{2\alpha}$ for $\sigma\le1$, and Lemma 4.1(a) gives
$e(\sigma)\ge\frac c2(\kappa\sigma)^{2\alpha}$.

---

## 5. I5 — VALID

Fix $0<\alpha<1$, $q\ge1$, $M\ge2$, $p\in(0,1)$; $m:=\min\{p,1-p\}\in(0,\frac12]$, $\pi:=p(1-p)\in[\frac m2,m]$. Take $x_0:=p$, with $F$,
$e(\cdot)$ as in §0. Let $\sigma_j:=2^{-j/2}$ and $\varepsilon_j:=e(\sigma_j)$, which is nonincreasing in $j$ by (0.3)(iii). Let $a_j$ be a minimiser,
so $\lvert F(v)-a_jv\rvert\le\varepsilon_j(1+v^2/\sigma_j^2)$ for all $v$. Put $S:=\sum_j2^{j\alpha}\varepsilon_j$. (The minimum defining $e_n(f;p)$ exists: the objective
is a convex, continuous, coercive function of the coefficients, since $\lVert\cdot\rVert_{C[0,1]}$ is a norm on $\Pi_q$ and the weight is $\ge(1+1/\Delta_n)^{-M}>0$.
Only upper bounds for it are used below.)

**Lemma 5.1 (slopes).** $\lvert a_0\rvert<3$ and $\lvert a_{j+1}-a_j\rvert\le5\cdot2^{j/2}\varepsilon_j$; hence $\lvert a_j\rvert\le3+5\sum_{i<j}2^{i/2}\varepsilon_i$.
*Proof.* $\lvert a_0\rvert\le\lvert F(1)\rvert+2\varepsilon_0<3$. At $v=\sigma_{j+1}$: $\lvert a_j-a_{j+1}\rvert\sigma_{j+1}\le\varepsilon_j(1+\frac12)+2\varepsilon_{j+1}\le\frac72\varepsilon_j$, and
$\frac72\cdot2^{(j+1)/2}\le5\cdot2^{j/2}$. $\square$

**Lemma 5.2 (conversion).** Let $n\ge1/\pi$ (so $\Delta:=\Delta_n(p)=(\pi/n)^{1/2}$), $\sigma\ge(n\pi)^{-1/2}$, and $a\in\mathbb R$, $\varepsilon\ge0$ with
$\lvert F(v)-av\rvert\le\varepsilon(1+v^2/\sigma^2)$ for all $v$. Then $e_n(f;p)\le16\varepsilon+(4+8\lvert a\rvert)/(m^2n)$.
*Proof.* Take $P(y):=f(p)+a(y-p)/\pi\in\Pi_1\subset\Pi_q$, $\theta(y):=\operatorname{logit}y-\operatorname{logit}p$ (so $f(y)-f(p)=F(\theta(y))$ for $y\in(0,1)$), and
$u:=\lvert y-p\rvert/\Delta$. Since $M\ge2$, the weight satisfies $(1+u)^{-M}\le(1+u)^{-2}$.
(i) $\lvert y-p\rvert\le m/2$. Every $y'$ between $p$ and $y$ has $\min\{y',1-y'\}\ge m/2$, so $y'(1-y')\ge m/4$, $\theta'(y')\le4/m$ and
$\lvert\theta''(y')\rvert=\lvert2y'-1\rvert/(y'(1-y'))^2\le16/m^2$. Hence $\lvert\theta(y)\rvert\le\frac4m\lvert y-p\rvert$ and $\lvert\theta(y)-(y-p)/\pi\rvert\le\frac8{m^2}(y-p)^2$
($\theta'(p)=1/\pi$). Using $\sigma^{-2}\le n\pi$, $(y-p)^2=\frac\pi nu^2$ and $\pi\le m$:
$\theta(y)^2/\sigma^2\le\frac{16}{m^2}(y-p)^2n\pi=\frac{16\pi^2}{m^2}u^2\le16u^2$. So
$\lvert f(y)-P(y)\rvert\le\varepsilon(1+16u^2)+\frac{8\lvert a\rvert}{m^2}\frac\pi nu^2\le\bigl(16\varepsilon+\frac{8\lvert a\rvert}{mn}\bigr)(1+u)^2$.
(ii) $\lvert y-p\rvert>m/2$ (this includes $y\in\{0,1\}$). Here $\lvert f(y)-P(y)\rvert<1+\lvert a\rvert/\pi\le1+2\lvert a\rvert/m$, and
$(1+u)^{-2}<u^{-2}<\frac{4\Delta^2}{m^2}=\frac{4\pi}{m^2n}\le\frac4{mn}$. So the weighted error is $\le\frac4{mn}+\frac{8\lvert a\rvert}{m^2n}$.
Both cases are $\le16\varepsilon+(4+8\lvert a\rvert)/(m^2n)$, since $1/m\le1/m^2$. $\square$

**Proof of I5(a).** Let $m_p:=\lceil\log_2(1/\pi)\rceil$. For $l\ge m_p$, $n=2^l\ge1/\pi$, and $j:=l-m_p$ satisfies
$\sigma_j=2^{-l/2}2^{m_p/2}\ge(n\pi)^{-1/2}$. Lemma 5.2 with $(a_j,\varepsilon_j)$ gives
$$e_{2^l}(f;p)\le16\,\varepsilon_{l-m_p}+\frac{4+8\lvert a_{l-m_p}\rvert}{m^2\,2^l}\qquad(l\ge m_p),$$
and $e_{2^l}(f;p)\le\sup\lvert f-\frac12\rvert<\frac12$ for $l<m_p$. By Lemma 5.1 and Tonelli,
$\sum_{l\ge m_p}2^{-l(1-\alpha)}\lvert a_{l-m_p}\rvert\le\frac{3}{1-2^{\alpha-1}}+5\sum_i2^{i/2}\varepsilon_i\sum_{l>i}2^{-l(1-\alpha)}\le\frac{3+5S}{1-2^{\alpha-1}}$, using
$2^{i/2}2^{-i(1-\alpha)}\le2^{i\alpha}$. Therefore
$$\sum_{l\ge0}2^{l\alpha}e_{2^l}(f;p)\le R(\alpha,m,S):=2^{m_p\alpha}\Bigl[\frac1{2(2^\alpha-1)}+16S\Bigr]+\frac{28+40S}{m^2(1-2^{\alpha-1})},$$
and $S\le C_\alpha\mathbf E_pN^\alpha<\infty$ by Theorem 3. $\square$

**Proof of I5(b).** For $p\in[\delta,1-\delta]$: $m\ge\delta$, $2^{m_p}\le2/\pi\le4/m\le4/\delta$, and $S\le C_\alpha\sup_{p'}\mathbf E_{p'}N^\alpha$. $R$ is increasing in $S$
and in $1/m$, so the supremum over $[\delta,1-\delta]$ is at most $R$ evaluated with $m=\delta$, $2^{m_p}=4/\delta$, $S=C_\alpha\sup\mathbf E N^\alpha$. This is finite. $\square$

*Remarks.* (1) Only $q\ge1$ (an affine $P$) and $M\ge2$ are used. $M\ge2$ is needed twice: to absorb $\theta(y)^2/\sigma^2\lesssim u^2$, and to make
the far region cost $O(1/n)$, which is summable against $2^{l\alpha}$ since $\alpha<1$. (2) In NOTE/constructor_A language: I5(b) is the
**necessity half of Conjecture D on every compact $[\delta,1-\delta]$ for $0<\alpha<1$**, and I5(a) is a pointwise version that also applies under
(P$_\alpha$). Neither says anything uniformly up to the endpoints.

---

## 6. I6 — VALID with $C=1/4$

**Lemma 6.1.** Let $\Phi:\mathbb R\to\mathbb R$ be bounded on bounded sets with $\lvert\Phi(\theta+h)+\Phi(\theta-h)-2\Phi(\theta)\rvert\le Lh^2$ for all
$\theta\in\mathbb R$, $h>0$. Then $\Phi\in C^1(\mathbb R)$ and $\mathrm{Lip}(\Phi')\le L$.
*Proof.* $g_\pm(\theta):=\frac L2\theta^2\pm\Phi(\theta)$ satisfy $\Delta_h^2g_\pm=Lh^2\pm\Delta^2_h\Phi\ge0$, so they are midpoint convex. Being bounded on bounded
intervals, they are convex (Bernstein–Doetsch; alternatively, $\Phi$ is continuous by (0.4), and a continuous midpoint-convex function is convex).
A convex function has one-sided derivatives with $g'_-\le g'_+$. Since $g_++g_-=L\theta^2$ is differentiable, the two nonnegative jumps
add up to $0$, so $g_\pm$ and hence $\Phi=\frac12(g_+-g_-)$ are differentiable. For $x<y$, monotonicity of $g'_\pm$ gives
$L(y-x)\pm(\Phi'(y)-\Phi'(x))\ge0$. $\square$

**Proof of I6.** Let $K:=\sup_p\mathbf E_pN<\infty$, $\theta\in\mathbb R$, $h>0$, $x:=e^\theta/(1+e^\theta)$. The logistic shifts of $x$ by $\pm h$ are
$e^{\theta\pm h}/(1+e^{\theta\pm h})$, so $f(x_{\pm h})=\Phi(\theta\pm h)$. Theorem 1(2) with $x_0=x$ and $\mu=\frac12(\delta_h+\delta_{-h})$ (mean $0$, variance $h^2$) gives
$$\bigl\lvert\tfrac12(\Phi(\theta+h)+\Phi(\theta-h))-\Phi(\theta)\bigr\rvert\le\mathbf E_x[1-e^{-Nh^2/8}]\le\tfrac{h^2}8\mathbf E_xN\le\tfrac{Kh^2}8 .$$
So $\lvert\Delta^2_h\Phi\rvert\le\frac K4h^2$, and Lemma 6.1 (with $\lvert\Phi\rvert<1$) gives $\Phi\in C^1(\mathbb R)$ and $\mathrm{Lip}(\Phi')\le K/4$. $\square$

*Remarks.* (1) Local version, by the same proof: if $\sup_{p\in I}\mathbf E_pN\le K_I$ on an interval $I\subset(0,1)$, then $\Phi$ is $C^1$ with
$\mathrm{Lip}(\Phi')\le K_I/4$ on $\operatorname{logit}(I)$. This strengthens the "Lipschitz" conclusion of Nacu–Peres Prop. 23 as quoted in NOTE §3.
(2) Fixed $N=k$, $Y\sim$ Bernoulli$(g(S_k))$: $\Phi''(\theta)=\operatorname{Cov}_\theta(g(S),(S-\mathbf ES)^2)$ and $\lvert\Phi''\rvert\le\operatorname{Var}S\le k/4$. The numerical worst case is
$\sup\lvert\Phi''\rvert=K/8$ (e.g. $k=2$, $g=(0,1,0)$, $\theta=0$), so $1/4$ is within a factor $2$ of optimal on that class.

---

## 7. Numerical checks (evidence only; `code_blind_B/`, outputs `*_out.txt`)

`factories.py` provides exactly computable factories in HNP's model. Fixed-$N$ factories toss $k\le12$ (resp. $30$) times and output
Bernoulli$(g(S_k))$. Random finite-state machines have $\le6$ states: each round tosses $(X,\xi)$ and outputs 0 or 1 or moves to another state, and each
state has a stopping move. For these, $f$ is computed by a linear solve and the joint law of $(N,S_N,Y)$ by dynamic programming, with the
truncation tail $<10^{-12}$ reported.

* `check_I1_tilt.py`: 3200 random (factory, $x_0$, mean-zero discrete $\mu$ with $2$–$10$ atoms, heavy tails allowed) triples. The chain
  $\lvert\int f(x_v)d\mu-f(x_0)\rvert\le\mathbf E(1-M_N)_+\le\mathbf E[1-e^{-N\sigma^2/8}]\le\min_n[P(N>n)+\frac{\sigma^2}8\mathbf E(N;N\le n)]$ had **0 violations**. Maximal ratios
  of consecutive terms: $1.0000$, $0.9974$, $1.0000$; worst LHS/RHS $=0.585$. The identity $\int f(x_v)d\mu-f(x_0)=\mathbf E_{x_0}[Y(M_N-1)]$ holds to
  $4\cdot10^{-16}$ (750 cases, fair-stop family). For $f(p)=p$ and two-point $\mu$, $\sup\mathrm{LHS}/\min\{1,\sigma^2/8\}=0.759$.
* `check_I2_I3.py` (with `elog.py`, which computes $e(f;x_0;\sigma)$ by convex minimisation over $a$ on a fine $v$-grid): over 420 cases,
  $\max e/\min_n[P(N>n)+\frac{\sigma^2}8\mathbf E(N;N\le n)]=0.318$, against the proven $2.5$. For I3 with $\alpha\in\{0.3,0.6,0.9\}$, the sum is computed directly
  for $j\le26$, plus the rigorous tail bound $e(\sigma)\le\sigma^2\sup_v\lvert F(v)-F'(0)v\rvert/v^2$. Then $\max\sum_j2^{j\alpha}e_j/(C_\alpha\mathbf EN^\alpha)=0.058$.
* `check_I4_cusp.py`: $2^{j\alpha}e(f;\frac12;2^{-j/2})$ for $j\le80$ stabilises at a positive constant for both cusps and $\alpha\in\{0.2,0.4,0.5,0.7,0.9\}$,
  e.g. $0.1319$ (even, $\alpha=0.4$) and $0.0601$ (odd, $\alpha=0.9$). The exception is the odd cusp at $2\alpha=1$, where it tends to $0$. The lower bounds of
  Lemma 4.1 hold in every computed case.
* `check_I5.py`: $e_n(f;p)$ is computed by linear programming with $q=1$, $M=2$, $n=2^l$, $l\le36$. The test functions are the even cusp at $\frac12$, a cusp at $0.3$
  tested at $p=0.3$, and a random Markov factory at $p\in\{0.2,0.5,0.85\}$. The conversion inequality
  $e_{2^l}\le16\varepsilon_{l-m_p}+(4+8\lvert a_{l-m_p}\rvert)/(m^22^l)$ always holds, with worst ratio $0.036$. For the cusps both $2^{l\alpha}e_{2^l}$ and $2^{j\alpha}\varepsilon_j$
  stay bounded below (divergent sums); for the smooth factory both decay.
* `check_I6.py`: fixed-$N$ ($k\le30$, 300 random $g$) gives $\max\sup\lvert\Phi''\rvert/(K/4)=0.5000$ (exact covariance formula). Fair-stop Markov
  factories (200; $\Phi''$ by central differences) give $0.385$. In 3983 random $(\text{factory},\theta,h)$ the pointwise bound
  $\lvert\Delta^2_h\Phi\rvert\le2\mathbf E[1-e^{-Nh^2/8}]\le\frac{h^2}4\mathbf E N$ had **0 violations**.

The proofs do not rely on any of these computations.

---

## 8. Notes for the coordinator

* Blindness respected (see header). All six proofs are self-contained. Facts used: the i.i.d.-coin likelihood ratio (0.1),
  Hoeffding's lemma (proved in (0.2)), Jensen, Tonelli/dominated convergence, and elementary convexity (Bernstein–Doetsch, or
  continuity via (0.4)). Nothing from HNP, Lorentz, Jackson or any preprint is used.
* Dependency chain: I1 ⇒ I2 (two-point measures) ⇒ I3 (dyadic summation, $\alpha<1$) ⇒ I4 and I5. I6 uses I1 directly (symmetric
  two-point measures, $n=\infty$).
* Consequences relative to NOTE §6: the cusp $f_0$ fails (P$_\alpha$) for $0<\alpha<1$ (FM9's open question). Proposition C is reproved without
  uniform tails. The necessity half of Conjecture D holds on compact subintervals for $0<\alpha<1$ (I5(b)), with a pointwise version (I5(a)).
  The case $\alpha\ge1$ (FM6) is untouched: I3's method fails there (§3 Remark 1), and I6 is a different, uniform, $\alpha=1$ statement.
* Points a hostile auditor should check: (i) the change of measure on $\mathcal G_N$ needs $P_{x_v}(N<\infty)=1$ for $\mu$-a.e. $v$, which comes from the
  factory definition (§1 Step 1). (ii) $\mathbf EM=1$ is what turns $\mathbf E[Y(M-1)]$ into $\pm\mathbf E(1-M)_+$ (Step 2). (iii) Jensen needs
  $\int\lvert vS_k-k\Lambda(v)\rvert d\mu<\infty$, which follows from (0.2) and finite variance. (iv) The model: auxiliary randomness independent of the
  $p$-coin with a $p$-free law. (v) In I5, the index shift $j=l-m_p$ and the requirement $\sigma_j\ge(n\pi)^{-1/2}$ in Lemma 5.2.

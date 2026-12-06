# Constructor A — P134-Q2: backward uniqueness for smooth $\mathcal G$ (analytic case for every self-adjoint $A$)

First-pass attack. Inputs: `NOTE.md`; NZ TeX `data/src/P134/main.tex` (eq. (1.1) `maineq` l. 432–434, (1.2) `gprop` l. 436–440,
weak solutions l. 442–444, Remark 1.2 `gammarmk` l. 466–477, Thm 1.3 `mainthm` l. 481–493, Lemma `techlem` and Cor. `techcor`
l. 566–620, Lemma `2.1lem` l. 622–660, proof of Thm 1.3 l. 662–1100); project results `targets/backward-uniqueness/{AUDIT,constructor_A,
constructor_B}.md`, `paper/backward-uniqueness/main.tex`. Code (constants only): `code_A/check_constants.py`.
Tags: **[proved]** = complete written proof below (audit pending); **[cited]** = theorem from the literature, hypotheses checked;
**[numerical]**; **[heuristic]**; **[open]**; **[conjecture]**.

---

## 0. Summary

**Mechanism.** NZ prove $C^\infty$ smoothing by energy estimates that never use the sign of $A$. Redoing their estimates for all
derivatives with factorial bookkeeping shows: if $\mathcal G$ is real-analytic (with a uniform radius along the trajectory), every bounded
solution is **real-analytic in $t$**, with an explicit radius $\ge t/(4Q)$ that does not depend on $A$. Backward uniqueness then follows from the
identity theorem. The degeneracy of $A$ (which is what allows the Lipschitz counterexamples) plays no role.

| # | Statement | Tag |
|---|---|---|
| A | (Analytic smoothing.) $A$ bounded self-adjoint (any sign, any kernel), $\mathcal G$ as in (1.2), $\varepsilon:=\|x\|_{L^\infty}$, and $\|D^l\mathcal G(z)\|\le C_{\mathcal G}\,l!\,\rho^{-l}$ for $l\ge2$, $\|z\|\le\varepsilon$. Then every bounded weak solution satisfies $\|x^{(k)}(t)\|\le \tfrac{5\sqrt2}{3}\,\varepsilon\,k!\,Q^{k-1/2}k^{-3/2}\,t^{-k}$ ($t>0$, $k\ge1$), $Q=40+12800\,\zeta(\tfrac32)^2(\tfrac53)^2(\tfrac\varepsilon\rho)^2(1+\tfrac{C_{\mathcal G}}\rho)^2$; so $x$ is real-analytic on $(0,\infty)$. | [proved] |
| B | (Backward uniqueness.) Under the hypotheses of A for $x_1,x_2$: $x_1=x_2$ a.e. on $(t',\infty)$ ⇒ $x_1=x_2$ a.e. on $(0,\infty)$. Local version: analyticity of $\mathcal G$ only near the tails gives uniqueness back to the time the tails enter the analyticity ball. | [proved] |
| C | (Bilinear / Boltzmann form.) $\mathcal G(x)=B(x,x)$, $B$ bounded bilinear, any bounded self-adjoint $A$: two weak solutions with $\operatorname{ess\,sup}\|x_i\|<1/(48\|B\|)$ agreeing on $(t',\infty)$ agree on $(0,\infty)$. Same for polynomial $\mathcal G$. | [proved] |
| L | (Linear $\mathcal G$, any $A$.) $A$ bounded self-adjoint (indefinite and non-injective allowed), $\|L\|<1$: every weak $L^2_{loc}$ solution of $(Ae)'=-e+Le$ vanishing on $(t',\infty)$ vanishes. No boundedness needed. (Paley–Wiener + Phragmén–Lindelöf.) | [proved] |
| D | (Dini threshold.) If a nonzero solution reaches $0$ at a finite time and $\mathcal G$ is differentiable at $0$, then $\int_0\beta(r)^2\,dr/r=\infty$, where $\beta$ is the modulus of differentiability at $0$. Proved for spirals (paper Prop. `prop:smooth`); the modulated construction (Prop V) and the ML counterexample (constructor_B Prop 5.5) sit exactly at the threshold. Would exclude $C^{1,\alpha}$ extinction examples. | [conjecture] |
| ML$_\infty$ | $A$ bounded self-adjoint, $P\in C^\infty((0,\infty);\mathcal L(\mathbb H))$ non-self-adjoint, $\sup\|P\|\le\frac14$: a bounded $C^\infty$ solution of $(Ae)'=-(I-P(t))e$ vanishing on $(t',\infty)$ vanishes. Implies Q2 for every $\mathcal G$ satisfying (1.2) (§6.2). For $A\ge0$ it is implied by the $C^\infty$ case of constructor_B's ML. | [open] |

**What is new relative to the project and NZ.** The project's positive results needed $A\ge0$ injective together with linear or
self-adjoint-derivative $\mathcal G$ (paper Thm `thm:bu`(c),(d)). The paper's open-problems section singles out exactly two
obstructions in the Boltzmann case: $A$ indefinite and $D\mathcal G$ not self-adjoint. Theorems A–C remove both for analytic
nonlinearities, which include the bilinear $B(x,x)$ of the application. Theorem L extends `thm:bu`(c) to indefinite and non-injective $A$.
Theorem A is also the analytic analogue of the derivative estimate in NZ Thm 1.3: factorial growth, with a radius of analyticity $\ge t/(4Q)$ that is uniform in
the operator $A$. For a $C^\infty$ counterexample (§6.1): the extinction must be flat (the project's transport counterexample vanishes to finite order),
$\mathcal G$ must be non-analytic near the tail, and the linearized coupling is $C^\infty$ through the extinction time.

**Main remaining gap.** Non-analytic $C^\infty$ nonlinearities (and $C^1$, $C^{1,\alpha}$ ones). For $C^\infty$ $\mathcal G$ everything reduces to the linear lemma ML$_\infty$ with a
$C^\infty$, non-self-adjoint, non-analytic coupling, for any sign of $A$ (§6.2).

---

## 1. Setting, notation and cited results

$\mathbb H$ is a real separable Hilbert space with norm $|\cdot|$ (we also write $\|\cdot\|$); $\mathcal L(\mathbb H)$ is the space of bounded operators.
$A\in\mathcal L(\mathbb H)$ is self-adjoint. For $l\ge1$, $D^l\mathcal G(z)$ is the $l$-th Fréchet derivative, a bounded symmetric $l$-linear map, with
$\|D^l\mathcal G(z)\|:=\sup\{|D^l\mathcal G(z)[h_1,\dots,h_l]|:\ |h_i|\le1\}$.

**(1.2)** $\mathcal G\in C^\infty(\mathbb H;\mathbb H)$, $\mathcal G(0)=0$, $\gamma:=\sup_z\|D\mathcal G(z)\|\le\frac14$, $\sup_z\|D^k\mathcal G(z)\|<\infty$ for all $k$.

**Theorem NZ [cited: NZ Thm 1.3 (`mainthm`), l. 481–493].** If $A$ is bounded self-adjoint and $\mathcal G$ satisfies (1.2), then every weak
$L^2_{loc}$ solution $x$ of (1.1) with $x\in L^\infty(0,\infty;\mathbb H)$ coincides a.e. with a function in $C^\infty((0,\infty);\mathbb H)$, and for every
$k\ge0$ there are $C,c>0$ with $|x^{(k)}(t)|\le Ce^{-ct}$ for $t\ge1$.
*Hypotheses checked:* no sign, injectivity or compactness of $A$ is assumed (l. 481: "For $A$ constant, bounded, and self-adjoint"); no
smallness of $x$ is assumed. We use only the qualitative content (smoothness, decay of every derivative). Henceforth $x$ denotes this
$C^\infty$ representative. Then $\sup_{t>0}|x(t)|=\|x\|_{L^\infty}=:\varepsilon$, and (1.1) holds at every $t>0$ (both sides are continuous).

**Consequences used below [proved, routine].** Put $z_k:=x^{(k)}$. Since $A$ is bounded, $(Ax)^{(k+1)}=Az_{k+1}$. Differentiating (1.1) $k$ times
(chain rule for the $C^\infty$ map $\mathcal G$ along the $C^\infty$ curve $x$) gives, for every $t>0$ and $k\ge0$,
$$Az_{k+1}=-z_k+\tfrac{d^k}{dt^k}\mathcal G(x(t)).\tag{1.3}$$
By Theorem NZ, $z_k\in L^2(t_0,\infty;\mathbb H)$ and $z_k(T)\to0$ as $T\to\infty$, for all $t_0>0$ and $k\ge0$.

### 1.1 Faà di Bruno in Taylor-coefficient form

Let $c_k(t):=z_k(t)/k!$. **Lemma F [proved].** For $k\ge1$ and $t>0$,
$$\frac1{k!}\frac{d^k}{dt^k}\mathcal G(x(t))=\sum_{l=1}^k\frac1{l!}\sum_{(a_1,\dots,a_l)\in\mathrm{Comp}(k,l)}D^l\mathcal G(x(t))\bigl[c_{a_1}(t),\dots,c_{a_l}(t)\bigr],$$
where $\mathrm{Comp}(k,l)$ is the set of ordered $l$-tuples of positive integers with sum $k$.

*Proof.* Fix $t$ and put $u(h):=x(t+h)-x(t)=\sum_{j=1}^kc_jh^j+o(h^k)$. Taylor's formula for $\mathcal G\in C^k$ at $x(t)$ gives
$\mathcal G(x(t+h))=\sum_{l=0}^k\frac1{l!}D^l\mathcal G(x(t))[u(h)^{\otimes l}]+o(|u(h)|^k)$, and $|u(h)|=O(h)$. Replacing $u(h)$ by $p(h):=\sum_{j\le k}c_jh^j$ in the
$l$-th term changes it by $O(h^{l-1})\,o(h^k)$, by multilinearity. Expanding $D^l\mathcal G[p(h)^{\otimes l}]$ by multilinearity, $\mathcal G(x(t+h))=P(h)+O(h^{k+1})+o(h^k)$, where
$P$ is the polynomial collecting the powers $h^m$, $m\le k$. The coefficient of $h^m$ in $P$ is the right side with $k$ replaced by $m$. By
uniqueness of the Taylor polynomial of the $C^k$ function $h\mapsto\mathcal G(x(t+h))$, this coefficient equals $\frac1{m!}\frac{d^m}{dt^m}\mathcal G(x(t))$. $\square$

The term $l=1$ is $D\mathcal G(x)[c_k]$. Define the remainder $R_k:=\frac{d^k}{dt^k}\mathcal G(x)-D\mathcal G(x)z_k$ ($R_0:=\mathcal G(x)-D\mathcal G(x)x$ is not used; $R_1=0$).
By Lemma F, for $k\ge2$,
$$\frac{R_k}{k!}=\sum_{l=2}^k\frac1{l!}\sum_{a\in\mathrm{Comp}(k,l)}D^l\mathcal G(x)[c_{a_1},\dots,c_{a_l}].\tag{1.4}$$
Every $a\in\mathrm{Comp}(k,l)$ with $l\ge2$ has $\max_ia_i\le k-1$. So (1.3) reads
$$Az_{k+1}=-z_k+D\mathcal G(x)z_k+R_k\qquad(k\ge1),\qquad Az_1=-x+\mathcal G(x).\tag{1.5}$$

### 1.2 The energy inequality (NZ's device, any sign of $A$)

**Lemma E [proved; it is NZ Lemma `techlem` + Cor. `techcor` on a half-line].** Let $t_0>0$, $\mu>0$, and let $z\in C^1([t_0,\infty);\mathbb H)$ with
$z(T)\to0$ as $T\to\infty$. Let $f\ge0$ be continuous and integrable on $[t_0,\infty)$, and suppose that $F:=\langle Az,z\rangle$ satisfies $F'\le-\mu|z|^2+f$ on
$[t_0,\infty)$. Then for $t_0\le t''<t$,
$$\mu\int_t^\infty|z|^2\le\int_{t''}^\infty f+\frac1{\mu\,(t-t'')^2}\int_{t''}^t|Az|^2 .$$

*Proof.* (i) Fix $\delta>0$. Since $|F|\le|Az||z|$, we have $|z|^2\ge F^2/(|Az|^2+\delta)$, hence $F'\le-gF^2+f$ with $g:=\mu/(|Az|^2+\delta)>0$ continuous.
Let $\Gamma(s):=F(s)-\int_{t''}^sf$. If $\Gamma(s)\le0$ for some $s\in(t'',t]$, then $F(t)=F(s)+\int_s^tF'\le\int_{t''}^sf+\int_s^tf$ (as $F'\le f$). Otherwise $\Gamma>0$ on
$(t'',t]$; then $F\ge\Gamma>0$ there, so $\Gamma'=F'-f\le-gF^2\le-g\Gamma^2$, and $(1/\Gamma)'\ge g$. Integrating over $[t''+\eta,t]$ and letting $\eta\downarrow0$ (note $1/\Gamma>0$)
gives $1/\Gamma(t)\ge\int_{t''}^tg$, i.e. $F(t)\le\int_{t''}^tf+(\int_{t''}^tg)^{-1}$. In both cases $F(t)\le\int_{t''}^tf+(\int_{t''}^tg)^{-1}$. By Cauchy–Schwarz, $(t-t'')^2\le\int g\int g^{-1}$, so
$F(t)\le\int_{t''}^tf+\frac{1}{\mu(t-t'')^2}\int_{t''}^t(|Az|^2+\delta)$. Let $\delta\downarrow0$.
(ii) For $T>t$: $\mu\int_t^T|z|^2\le F(t)-F(T)+\int_t^Tf$. As $T\to\infty$, $F(T)\to0$ because $z(T)\to0$. Combine with (i). $\square$

No sign of $A$ is used: $F$ may be negative.

**Lemma E′ (application to the derivatives) [proved].** For $k\ge1$, $t_0>0$, $t_0\le t''<t$, with $I_k(t):=\int_t^\infty|z_k|^2$,
$$(1-\gamma)^2I_k(t)\le\int_{t''}^\infty|R_k|^2+\frac1{(t-t'')^2}\int_{t''}^t|Az_k|^2 .\tag{1.6}$$

*Proof.* $F:=\langle Az_k,z_k\rangle$ is $C^1$ with $F'=2\langle Az_{k+1},z_k\rangle$ (self-adjointness). By (1.5) and $\langle D\mathcal G(x)z_k,z_k\rangle\le\gamma|z_k|^2$,
$F'\le-2(1-\gamma)|z_k|^2+2|R_k||z_k|\le-(1-\gamma)|z_k|^2+|R_k|^2/(1-\gamma)$. Apply Lemma E with $\mu=1-\gamma$, $f=|R_k|^2/(1-\gamma)$ (integrable by
Theorem NZ, since $R_k$ is a finite sum of bounded multilinear maps applied to derivatives that decay exponentially) and multiply by $1-\gamma$. $\square$

**Lemma P (pointwise interpolation) [proved].** For $a\ge0$ and $t>0$: $|z_a(t)|^2\le2\,I_a(t)^{1/2}I_{a+1}(t)^{1/2}$.

*Proof.* $|z_a(t)|^2=-\int_t^\infty\frac{d}{d\tau}|z_a|^2=-2\int_t^\infty\langle z_a,z_{a+1}\rangle$, using $z_a(T)\to0$; then Cauchy–Schwarz. $\square$

---

## 2. Theorem A: analytic smoothing for every bounded self-adjoint $A$

**Theorem A [proved].** Let $A\in\mathcal L(\mathbb H)$ be self-adjoint, let $\mathcal G$ satisfy (1.2), and let $x\in L^\infty(0,\infty;\mathbb H)$ be a weak $L^2_{loc}$
solution of (1.1). Put $\varepsilon:=\|x\|_{L^\infty}$, $\gamma:=\sup\|D\mathcal G\|\le\frac14$ and $K:=\frac{1+\gamma}{1-\gamma}\le\frac53$. Assume there are $C_{\mathcal G}\ge0$ and $\rho>0$ with
$$\|D^l\mathcal G(z)\|\le C_{\mathcal G}\,l!\,\rho^{-l}\qquad(l\ge2,\ \|z\|\le\varepsilon).\tag{2.1}$$
Let $\zeta:=\zeta(\tfrac32)=2.6123\ldots$ and
$$Q:=40+12800\,\zeta^2K^2\Bigl(\frac\varepsilon\rho\Bigr)^2\Bigl(1+\frac{C_{\mathcal G}}\rho\Bigr)^2 .$$
Then the $C^\infty$ representative of $x$ satisfies, for all $t>0$ and $k\ge1$,
$$\|x^{(k)}(t)\|\le\sqrt2\,\varepsilon K\;k!\;Q^{k-\frac12}\,k^{-3/2}\,t^{-k},\qquad
\Bigl(\int_t^\infty\|x^{(k)}\|^2\Bigr)^{1/2}\le\varepsilon K\;k!\;Q^{k-1}\,k^{-2}\,t^{-k+\frac12}.\tag{2.2}$$
Consequently $x$ is real-analytic on $(0,\infty)$: for every $t>0$ and $|h|\le t/(4Q)$, $x(t+h)=\sum_{k\ge0}x^{(k)}(t)h^k/k!$ (norm-convergent series).

*Remarks.* (i) $Q$ does not depend on $A$. No injectivity, positivity or compactness of $A$ is used, and $\varepsilon$ need not be small.
(ii) For linear $\mathcal G$ we have $C_{\mathcal G}=0$ and $\rho$ is arbitrary, so $Q=40$. Even for $\mathcal G=0$ the $t$-dependence cannot be improved beyond the constant: for
$A=M_s$ (multiplication by $s$ on $L^2((0,1);ds)$), $x(t)=x_0e^{-t/s}$ solves $(Ax)'=-x$, and $\sup_s s^{-k}e^{-t/s}=(k/(et))^k$. So for $x_0$ concentrated near
$s=t/k$, $\|x^{(k)}(t)\|\approx(k/(et))^k\|x_0\|\approx k!\,t^{-k}(2\pi k)^{-1/2}\|x_0\|$. For $x_0\equiv1$ the radius of analyticity at $t$ is exactly $t$: $x$ is holomorphic on
$\operatorname{Re}t>0$, and an $L^2$-valued extension to some real $t_1<0$ would have to equal $e^{-t_1/s}$ on every $[\delta,1]$ (test against functions supported there), which is not in
$L^2(0,1)$ [proved, elementary].
(iii) Example: suppose $\mathcal G$ extends to a holomorphic map on $\{w\in\mathbb H_{\mathbb C}:|w|<\varepsilon+R\}$ that is bounded by $M$. Cauchy's estimate on the discs
$\lambda\mapsto\mathcal G(z+\lambda h)$ gives $|D^l\mathcal G(z)[h,\dots,h]|\le M\,l!\,R^{-l}|h|^l$ for $|z|\le\varepsilon$. The general polarization inequality (norm of a symmetric
$l$-linear map $\le\frac{l^l}{l!}\times$ norm of its diagonal) and $l^l\le e^l\,l!$ then give (2.1) with $C_{\mathcal G}=M$ and $\rho=R/e$. This is not used below; the case used in §3
(polynomial $\mathcal G$) is checked directly.

### 2.1 Notation for the proof
Fix $t_0>0$. For $t>t_0$ write $s:=t-t_0$, and for $\tau>t_0$ write $u:=\tau-t_0$. With $z_k=x^{(k)}$, $c_k=z_k/k!$, $I_k(t)=\int_t^\infty|z_k|^2$, put
$$\iota_k(t):=\frac{I_k(t)^{1/2}}{k!},\qquad r_j(\tau):=\frac1{j!}\Bigl(\int_\tau^\infty|R_j|^2\Bigr)^{1/2},\qquad b_k:=\varepsilon K\,Q^{k-1}k^{-2},\qquad m_a:=\bigl(2(a+1)b_ab_{a+1}\bigr)^{1/2}.$$
All of these are finite by Theorem NZ. The induction hypothesis is
$$(H_k)\qquad \iota_k(t)\le b_k\,s^{-k+\frac12}\quad\text{for all }t>t_0 .$$
Explicitly, $m_a=\sqrt2\,\varepsilon K\,Q^{a-\frac12}a^{-1}(a+1)^{-1/2}\le\sqrt2\,\varepsilon K\,Q^{a-\frac12}a^{-3/2}$.

**Step 0 (pointwise bounds from $(H_a),(H_{a+1})$).** By Lemma P, $|c_a(\tau)|^2=|z_a(\tau)|^2/a!^2\le2I_a^{1/2}I_{a+1}^{1/2}/a!^2=2(a+1)\iota_a(\tau)\iota_{a+1}(\tau)$.
Hence, if $(H_a)$ and $(H_{a+1})$ hold, then
$$|c_a(\sigma)|\le m_a\,(\sigma-t_0)^{-a}\le m_a\,u^{-a}\qquad(\sigma\ge\tau>t_0).\tag{2.3}$$

**Step 1 ($k=1$).** Since $R_1=0$, (1.6) with $t''=t_0$ gives $(1-\gamma)^2I_1(t)\le s^{-2}\int_{t_0}^t|Az_1|^2$. By (1.5), $|Az_1|=|-x+\mathcal G(x)|\le(1+\gamma)|x|\le(1+\gamma)\varepsilon$
(mean value inequality and $\mathcal G(0)=0$). So $\int_{t_0}^t|Az_1|^2\le(1+\gamma)^2\varepsilon^2s$ and $\iota_1(t)\le K\varepsilon s^{-1/2}=b_1s^{-1/2}$. This is $(H_1)$.

### 2.2 The nonlinear remainder

**Lemma S (composition sum) [proved].** For $j\ge2$ and $2\le l\le j$, let $i_*(a)$ be an index with $a_{i_*}=\max_ia_i$ (the smallest such index). Then
$$S(j,l):=\sum_{a\in\mathrm{Comp}(j,l)}a_{i_*}^{-2}\prod_{i\ne i_*}a_i^{-3/2}\le l^3\,\zeta^{\,l-1}\,j^{-2}.$$
*Proof.* $a_{i_*}\ge j/l$, so $a_{i_*}^{-2}\le l^2j^{-2}$. For a fixed index $i\in\{1,\dots,l\}$, the map $a\mapsto(a_{i'})_{i'\ne i}$ is injective on $\mathrm{Comp}(j,l)$ (the sum
fixes $a_i$), so $\sum_a\prod_{i'\ne i}a_{i'}^{-3/2}\le\zeta^{l-1}$. Summing over the $l$ possible values of $i_*$ gives the claim. $\square$
[numerical check: the ratio $S(j,l)/(l^3\zeta^{l-1}j^{-2})$ is $\le0.27$ for $j\le22$; `code_A/check_constants.py`.]

**Lemma R [proved].** Let $j\ge2$ and $\tau>t_0$. Assume $(H_a)$ for all $a\le j-1$, and assume (2.3) for every $a\le j/2$. (By Step 0, the latter holds if $(H_a)$ holds for all
$a\le\lfloor j/2\rfloor+1$.) Then, with
$$\theta:=\frac{\sqrt2\,\zeta\,\varepsilon K}{\rho\sqrt Q},\qquad\Phi(\theta):=\sum_{l\ge2}l^3\theta^{l-1},$$
we have $r_j(\tau)\le\frac{C_{\mathcal G}}{\rho}\,\Phi(\theta)\,b_j\,u^{-j+\frac12}$.

*Proof.* By (1.4) and (2.1) (note $|x(\sigma)|\le\varepsilon$), for $\sigma>t_0$:
$|R_j(\sigma)|/j!\le C_{\mathcal G}\sum_{l=2}^j\rho^{-l}\sum_{a\in\mathrm{Comp}(j,l)}\prod_i|c_{a_i}(\sigma)|$. Fix $a$ with $l\ge2$ parts and let $i_*=i_*(a)$. Then $a_{i_*}\le j-1$, and every other part satisfies
$a_i\le\min(a_{i_*},j-a_{i_*})\le j/2$. Bound the other factors by (2.3) on $(\tau,\infty)$ and take the $L^2(\tau,\infty)$ norm of the remaining factor using $(H_{a_{i_*}})$:
$$\Bigl\|\prod_i|c_{a_i}|\Bigr\|_{L^2(\tau,\infty)}\le\iota_{a_{i_*}}(\tau)\prod_{i\ne i_*}m_{a_i}u^{-a_i}\le b_{a_{i_*}}\prod_{i\ne i_*}m_{a_i}\cdot u^{-j+\frac12}.$$
Insert $b_{a}=\varepsilon KQ^{a-1}a^{-2}$ and $m_a\le\sqrt2\varepsilon KQ^{a-1/2}a^{-3/2}$. Since $\sum_ia_i=j$,
$b_{a_{i_*}}\prod_{i\ne i_*}m_{a_i}\le b_j\,j^2\,(\sqrt2\varepsilon K/\sqrt Q)^{l-1}\,a_{i_*}^{-2}\prod_{i\ne i_*}a_i^{-3/2}$. Summing over $a$ with Lemma S,
$$r_j(\tau)\le C_{\mathcal G}\,b_j\,u^{-j+\frac12}\sum_{l=2}^j\rho^{-l}\Bigl(\frac{\sqrt2\varepsilon K}{\sqrt Q}\Bigr)^{l-1}l^3\zeta^{l-1}=\frac{C_{\mathcal G}}\rho\,b_j\,u^{-j+\frac12}\sum_{l=2}^jl^3\theta^{l-1}.\qquad\square$$

If $\theta\le\frac1{16}$ then $\Phi(\theta)\le10\,\theta$ (since $\sum_{l\ge2}l^3 16^{-(l-2)}=9.97\ldots$; `code_A`). Put $\eta:=10\,\theta\,C_{\mathcal G}/\rho$, so that $r_j(\tau)\le\eta\,b_j\,u^{-j+\frac12}$.

**Conditions on $Q$.** We use:
(Q1) $Q\ge40$; (Q2) $\theta\le\frac1{16}$; (Q3) $\eta\le\frac18$, i.e. $\theta\le\rho/(80C_{\mathcal G})$; (Q4) $Q\ge256\,C_{\mathcal G}^2\varepsilon^2K^2\rho^{-4}(1-\gamma)^{-2}$.
The choice of $Q$ in Theorem A satisfies all four. (Q2) is $Q\ge512\zeta^2K^2\varepsilon^2/\rho^2$. (Q3) is $Q\ge12800\zeta^2K^2\varepsilon^2C_{\mathcal G}^2/\rho^4$. (Q4) follows from (Q3), since
$12800\zeta^2\ge256\cdot\frac{16}9\ge256(1-\gamma)^{-2}$. [Also checked on a grid in `code_A`.]

### 2.3 Induction step

**Step $k=2$ (absorption).** Let $N:=\sup_{\sigma>t_0}(\sigma-t_0)^{3/2}\iota_2(\sigma)$. Then $N<\infty$: as $\sigma\downarrow t_0$, $\iota_2(\sigma)\le\iota_2(t_0)<\infty$, and as $\sigma\to\infty$,
$\iota_2(\sigma)$ decays exponentially (Theorem NZ). Take $t''=t-s/2$ in (1.6), so $t''-t_0=s/2$, and use $R_1=0$ together with (1.5) for $k=1$:
$Az_2=-z_1+D\mathcal G(x)z_1$, hence $|Az_2|\le(1+\gamma)|z_1|$. Thus $\frac{1}{(t-t'')^2}\int_{t''}^t|Az_2|^2\le\frac{4}{s^2}(1+\gamma)^2I_1(t'')$. Dividing (1.6) by
$2!^2=4$ (recall $I_1=\iota_1^2$, $I_2=4\iota_2^2$):
$$(1-\gamma)^2\iota_2(t)^2\le r_2(t'')^2+s^{-2}(1+\gamma)^2\iota_1(t'')^2,\qquad \iota_1(t'')^2\le b_1^2(s/2)^{-1}.$$
Next, $R_2=D^2\mathcal G(x)[z_1,z_1]$, so $r_2(\tau)\le\frac12\cdot2C_{\mathcal G}\rho^{-2}\,\| |z_1|^2\|_{L^2(\tau,\infty)}\le C_{\mathcal G}\rho^{-2}\sup_{\sigma\ge\tau}|z_1(\sigma)|\;\iota_1(\tau)$. By Lemma P,
$|z_1(\sigma)|^2\le2\iota_1(\sigma)\cdot2\iota_2(\sigma)\le4b_1N(\sigma-t_0)^{-2}$. With $(H_1)$, $r_2(\tau)\le2C_{\mathcal G}\rho^{-2}b_1^{3/2}N^{1/2}u^{-3/2}$. At $\tau=t''$ ($u=s/2$):
$$(1-\gamma)^2\iota_2(t)^2\le32\,C_{\mathcal G}^2\rho^{-4}b_1^3N\,s^{-3}+2(1+\gamma)^2b_1^2\,s^{-3}.$$
Multiply by $s^3$ and take the supremum over $t>t_0$: $(1-\gamma)^2N^2\le\alpha N+\beta$ with $\alpha=32C_{\mathcal G}^2\rho^{-4}b_1^3$ and $\beta=2(1+\gamma)^2b_1^2$. Hence
$N\le\alpha(1-\gamma)^{-2}+\beta^{1/2}(1-\gamma)^{-1}=32C_{\mathcal G}^2\rho^{-4}\varepsilon^3K^3(1-\gamma)^{-2}+\sqrt2\,\varepsilon K^2$. By (Q4) the first term is $\le\varepsilon KQ/8$. By (Q1) and $K\le\frac53$,
the second is $\le\varepsilon KQ/8$. So $N\le\varepsilon KQ/4=b_2$, which is $(H_2)$.

**Step $k\ge3$.** Assume $(H_a)$ for $a\le k-1$. Take $t''=t-s/k$, so $s'':=t''-t_0=s(k-1)/k$. By (1.5) for $k-1\ge1$,
$|Az_k|^2\le2(1+\gamma)^2|z_{k-1}|^2+2|R_{k-1}|^2$. Dividing (1.6) by $k!^2$ and using $k^2(k-1)!^2=k!^2$:
$$(1-\gamma)^2\iota_k(t)^2\le r_k(t'')^2+2s^{-2}\bigl[(1+\gamma)^2\iota_{k-1}(t'')^2+r_{k-1}(t'')^2\bigr].\tag{2.4}$$
Lemma R applies to $r_k$ and to $r_{k-1}$ ($k-1\ge2$). The required $(H_a)$ have $a\le\max(k-1,\lfloor k/2\rfloor+1)=k-1$, because $k\ge3$. So
$r_k(t'')\le\eta b_ks''^{-k+\frac12}$, $r_{k-1}(t'')\le\eta b_{k-1}s''^{-k+\frac32}$, and $\iota_{k-1}(t'')\le b_{k-1}s''^{-k+\frac32}$. Now use
$(k/(k-1))^{2k-1}\le8\le2e^2$ and $(k/(k-1))^{2k-3}\le e^2$ for $k\ge2$, together with $b_{k-1}/b_k=k^2/((k-1)^2Q)\le4/Q$:
$$(1-\gamma)^2\iota_k(t)^2\le e^2b_k^2s^{-2k+1}\Bigl[2\eta^2+\frac{32\bigl((1+\gamma)^2+\eta^2\bigr)}{Q^2}\Bigr]\le0.4642\,b_k^2s^{-2k+1}.$$
The last inequality uses $\gamma\le\frac14$, $\eta\le\frac18$ and $Q\ge40$. Since $(1-\gamma)^2\ge\frac9{16}=0.5625$, $(H_k)$ follows. By induction, $(H_k)$ holds for all $k\ge1$.

### 2.4 Conclusion of the proof of Theorem A
By Step 0, $|x^{(k)}(t)|=k!|c_k(t)|\le k!\,m_k\,(t-t_0)^{-k}$, and $(H_k)$ is the $L^2$ bound with $t-t_0$ in place of $t$. The constants do not depend on $t_0$;
letting $t_0\downarrow0$ gives (2.2). For analyticity, put $M:=\sqrt2\varepsilon KQ^{-1/2}$, so that $|x^{(n)}(\sigma)|/n!\le M(Q/\sigma)^n$. For $|h|\le t/(4Q)$ and $\sigma$ between $t$ and $t+h$,
$\sigma\ge t(1-\frac1{160})$, so $Q|h|/\sigma\le\frac12$. Taylor's formula with remainder for the $C^\infty$ $\mathbb H$-valued function $x$ gives
$|x(t+h)-\sum_{k<n}x^{(k)}(t)h^k/k!|\le\sup_\sigma|x^{(n)}(\sigma)||h|^n/n!\le M2^{-n}\to0$. $\square$

**Where the proof differs from NZ.** NZ prove $|x^{(k)}|\le C_kt^{-k}$ with unspecified $C_k$. The new points are: (a) the choice $t''=t-s/k$, which costs
only the bounded factor $(k/(k-1))^{2k}\le e^2\cdot\frac{k^2}{(k-1)^2}$ per step instead of a factor that grows with $k$; (b) the bookkeeping by Taylor coefficients $c_k=x^{(k)}/k!$ with
weights $k^{-2}$, which makes the Faà di Bruno sum summable (Lemma S); (c) placing the $L^2$ norm on the largest part of each composition, which needs
only the $(H_a)$ with $a\le k-1$; (d) absorption at $k=2$, the only step where the largest part of the remainder has index $k-1$ while the pointwise bound needs $(H_k)$.

---

## 3. Backward uniqueness for analytic nonlinearities

**Lemma I (identity theorem) [proved].** Let $J\subset\mathbb R$ be an open interval and let $y:J\to\mathbb H$ be $C^\infty$ and real-analytic (near each point equal to its
norm-convergent Taylor series). If $y=0$ on a nonempty open subinterval, then $y\equiv0$ on $J$.
*Proof.* The set $Z=\{t\in J:\ y^{(k)}(t)=0\ \forall k\}$ is closed in $J$ (continuity of each $y^{(k)}$), open (if $t\in Z$, $y$ vanishes near $t$ by its Taylor series, so all derivatives
vanish near $t$), and nonempty. $J$ is connected. $\square$

**Corollary B [proved].** Let $A$ be bounded self-adjoint and let $\mathcal G$ satisfy (1.2). Let $x_1,x_2\in L^\infty(0,\infty;\mathbb H)$ be weak $L^2_{loc}$ solutions of (1.1) and put
$\varepsilon:=\max_i\|x_i\|_{L^\infty}$. If (2.1) holds on $\{\|z\|\le\varepsilon\}$ and $x_1=x_2$ a.e. on $(t',\infty)$ for some $t'>0$, then $x_1=x_2$ a.e. on $(0,\infty)$.
*Proof.* By Theorem NZ, each $x_i$ has a $C^\infty$ representative. The two representatives agree on $(t',\infty)$ (continuous functions equal a.e.). By Theorem A (with
$\|x_i\|_\infty\le\varepsilon$, so (2.1) holds on the relevant ball) both are real-analytic on $(0,\infty)$. Lemma I applies to their difference. $\square$

**Corollary B$'$ (local version) [proved].** Let $A$, $\mathcal G$, $x_1,x_2$ be as in Corollary B, except that (2.1) is assumed only on a ball $\{\|z\|\le r\}$. Let
$T_*:=\inf\{T>0:\ \|x_i(t)\|\le r\ \forall t\ge T,\ i=1,2\}$, which is finite because $x_i(t)\to0$ (Theorem NZ). If $x_1=x_2$ on $(t',\infty)$, then $x_1=x_2$ on $(T_*,\infty)$.
*Proof.* Every ingredient of the proof of Theorem A at a base point $t_0$ uses $x$ only on $[t_0,\infty)$: the energy inequality (1.6) with $t''\ge t_0$, Lemma F at
times $\sigma\ge t_0$, Step 1 with $\int_{t_0}^t|x|^2\le s\sup_{[t_0,\infty)}|x|^2$, and the finiteness of $N$. So for $t_0>T_*$ Theorem A holds on $(t_0,\infty)$ with $\varepsilon$ replaced by
$\sup_{t\ge t_0}\|x(t)\|\le r$ and $t$ replaced by $t-t_0$ in (2.2). Hence $x_1,x_2$ are real-analytic on $(T_*,\infty)$, and Lemma I applies on $(T_*,\infty)$. $\square$

In particular, if (2.1) holds on $\{\|z\|\le r\}$, then **small** solutions ($\|x_i\|_\infty\le r$) are backward unique. This is the "small $L^\infty$" form of Q2.

**Corollary C (analytic near $0$; bilinear and polynomial $\mathcal G$) [proved].** Let $A$ be bounded self-adjoint. Let $\mathcal G_0$ be defined and $C^\infty$ on an open ball
$\{\|z\|<r_0\}$, with $\mathcal G_0(0)=0$, $\ell_0:=\|D\mathcal G_0(0)\|<\frac14$, and $\|D^l\mathcal G_0(z)\|\le C_{\mathcal G}\,l!\,\rho^{-l}$ for $l\ge2$ and $\|z\|<r_0$, where $C_{\mathcal G}>0$. Put
$$r_1:=\min\Bigl(\frac{r_0}2,\ \frac{(\frac14-\ell_0)\rho^2}{12\,C_{\mathcal G}}\Bigr).$$
Then two weak $L^2_{loc}$ solutions $x_1,x_2$ of $\frac{d}{dt}(Ax)=-x+\mathcal G_0(x)$ with $\operatorname{ess\,sup}_t\|x_i(t)\|<r_1$ that agree a.e. on $(t',\infty)$ agree a.e. on $(0,\infty)$.
For $\mathcal G_0(x)=B(x,x)$ with $B$ a bounded bilinear map (NZ Remark 1.1 `Brmk`, l. 455–463: the setting of the kinetic/Boltzmann applications) we have $\ell_0=0$,
$C_{\mathcal G}=\|B\|$, $\rho=1$, $r_0=\infty$, so $r_1=1/(48\|B\|)$.

*Proof.* Write $\mathcal G_0(z)=Lz+\mathcal N(z)$ with $L:=D\mathcal G_0(0)$. Then $D^2\mathcal N=D^2\mathcal G_0$, so $\|D^2\mathcal N\|\le2C_{\mathcal G}\rho^{-2}$ and, by Taylor's formula on the ball,
$\|D\mathcal N(z)\|\le2C_{\mathcal G}\rho^{-2}\|z\|$ and $\|\mathcal N(z)\|\le C_{\mathcal G}\rho^{-2}\|z\|^2$. Choose $\chi\in C^\infty(\mathbb R)$ with $0\le\chi\le1$, $\chi=1$ on $(-\infty,1]$, $\chi=0$ on $[4,\infty)$ and
$|\chi'|\le\frac12$ (possible because the transition interval $[1,4]$ has length $3>2$). Put $\varphi(z):=\chi(\|z\|^2/r_1^2)$ and
$$\tilde{\mathcal G}(z):=Lz+\varphi(z)\mathcal N(z)\quad(\|z\|<r_0),\qquad\tilde{\mathcal G}(z):=Lz\quad(\|z\|\ge r_0).$$
If $2r_1=r_0$, first replace $r_1$ by a number in $(\max_i\operatorname{ess\,sup}\|x_i\|,\,r_1)$; all inequalities below still hold. Then $2r_1<r_0$, and $\varphi\mathcal N$ vanishes on
$\{2r_1\le\|z\|<r_0\}$, so $\tilde{\mathcal G}$ is $C^\infty$ on $\mathbb H$. All its derivatives are bounded: derivatives of $\varphi$ are polynomials in $z$ and the directions times derivatives of
$\chi$, supported in $\{\|z\|\le2r_1\}$, and the derivatives of $\mathcal N$ are bounded there by hypothesis.
Also $\tilde{\mathcal G}(0)=0$. On $\{\|z\|\le2r_1\}$ we have $\|D\varphi(z)\|=|\chi'|\cdot2\|z\|/r_1^2\le2/r_1$, hence
$$\|D\tilde{\mathcal G}(z)\|\le\ell_0+\frac2{r_1}\,C_{\mathcal G}\rho^{-2}(2r_1)^2+2C_{\mathcal G}\rho^{-2}(2r_1)=\ell_0+12\,C_{\mathcal G}\rho^{-2}r_1\le\frac14,$$
and $\|D\tilde{\mathcal G}\|=\|L\|=\ell_0$ elsewhere. So $\tilde{\mathcal G}$ satisfies (1.2). Since $\tilde{\mathcal G}=\mathcal G_0$ on the open ball $\{\|z\|<r_1\}$, every $x_i$ is a weak solution for
$\tilde{\mathcal G}$ (the equations agree for a.e. $t$), and $D^l\tilde{\mathcal G}=D^l\mathcal G_0$ on that open ball. Hence (2.1) holds for $\tilde{\mathcal G}$ on $\{\|z\|\le\varepsilon\}$, where
$\varepsilon:=\max_i\operatorname{ess\,sup}\|x_i\|<r_1$. Corollary B applies. For the bilinear case, $D\mathcal G_0(z)h=B(z,h)+B(h,z)$, $D^2\mathcal G_0(z)[h,k]=B(h,k)+B(k,h)$ (norm $\le2\|B\|=\|B\|\cdot2!\cdot1^{-2}$),
and $D^l\mathcal G_0=0$ for $l\ge3$. $\square$

*Scope.* No sign, injectivity or compactness of $A$ is assumed. So Corollary C covers the indefinite kinetic multiplier $A=\xi_1/\langle\xi\rangle$, which is the case the
project paper (§`ss:open`) lists as the main obstruction, and it allows non-self-adjoint $D\mathcal G$ (for example a non-symmetric $B$). The same holds for any polynomial
$\mathcal G_0=\sum_{m=1}^MB_m(x,\dots,x)$ with $\|B_1\|<\frac14$ (bounded $m$-linear $B_m$), with explicit $C_{\mathcal G}$ and $\rho$ on bounded balls.

---

## 4. Theorem L: linear $\mathcal G$, any bounded self-adjoint $A$

**Theorem L [proved].** Let $A\in\mathcal L(\mathbb H)$ be self-adjoint (no sign or injectivity assumption) and $L\in\mathcal L(\mathbb H)$ with $\ell:=\|L\|<1$ (not necessarily
self-adjoint). Let $e\in L^2_{loc}(0,\infty;\mathbb H)$ with $Ae\in H^1_{loc}(0,\infty;\mathbb H)$ satisfy $(Ae)'=-e+Le$ in $L^2_{loc}$, and suppose $e=0$ a.e. on $(t',\infty)$. Then $e=0$ a.e. on $(0,\infty)$.
(No boundedness of $e$ is assumed. For $A\ge0$ injective this is paper Thm `thm:bu`(c).)

*Proof.* Work in the complexification $\mathbb H_{\mathbb C}$. $A$ extends to a self-adjoint operator and $L$ to an operator of the same norm (for real Hilbert spaces,
$|L(u+iv)|^2=|Lu|^2+|Lv|^2$). Fix $a\in(0,t'/2)$. We show $e=0$ a.e. on $(2a,\infty)$; since $a$ is arbitrary, this proves the theorem.

*Step 1 (localization).* Take $\psi\in C^\infty(\mathbb R)$ with $\psi=0$ on $(-\infty,a]$ and $\psi=1$ on $[2a,\infty)$. Put $w:=\psi e$ on $(0,\infty)$ and $w:=0$ on $(-\infty,0]$. Then
$w\in L^2(\mathbb R;\mathbb H)$ with $\operatorname{supp}w\subset[a,t']$; $Aw=\psi Ae\in H^1(\mathbb R)$ with support in $[a,t']$; and
$$(Aw)'+(I-L)w=f:=\psi'Ae,\qquad f\in L^2(\mathbb R),\quad\operatorname{supp}f\subset[a,2a].$$

*Step 2 (Fourier–Laplace).* For $\zeta\in\mathbb C$ let $\hat w(\zeta):=\int w(t)e^{-i\zeta t}dt$, and define $\hat f$ likewise. These are entire functions (compact support, Bochner integrals),
and $\widehat{(Aw)'}(\zeta)=i\zeta A\hat w(\zeta)$ (integration by parts; $Aw\in H^1$ with compact support). Hence
$$(I+i\zeta A-L)\,\hat w(\zeta)=\hat f(\zeta)\qquad(\zeta\in\mathbb C).\tag{4.1}$$
Since $|e^{-i\zeta t}|=e^{t\operatorname{Im}\zeta}$, we have $|\hat w(\zeta)|\le\|w\|_{L^1}e^{t'\operatorname{Im}\zeta}$ and $|\hat f(\zeta)|\le\|f\|_{L^1}e^{2a\operatorname{Im}\zeta}$ for $\operatorname{Im}\zeta\ge0$.

*Step 3 (resolvent bound in a double sector).* Let $\zeta=|\zeta|e^{i\phi}$. The operator $I+i\zeta A$ is normal, with spectrum $\{1+i\zeta\lambda:\lambda\in\sigma(A)\}$. For real $\mu$,
$|1+i\mu e^{i\phi}|^2=1-2\mu\sin\phi+\mu^2\ge\cos^2\phi$. Hence $\|(I+i\zeta A)^{-1}\|\le1/|\cos\phi|$ (for a normal operator the norm of the inverse is the reciprocal of the distance from $0$ to the
spectrum). Fix $\delta>0$ with $\ell+\delta<1$. On the double sector $S_\delta:=\{|\cos\arg\zeta|\ge\ell+\delta\}$ a Neumann series gives
$\|(I+i\zeta A-L)^{-1}\|\le(|\cos\phi|-\ell)^{-1}\le\delta^{-1}$. So by (4.1), $|\hat w(\zeta)|\le|\hat f(\zeta)|/\delta$ on $S_\delta$.

*Step 4 (boundedness in the upper half-plane).* Put $V(\zeta):=e^{2ia\zeta}\hat w(\zeta)$; it is entire. On $S_\delta\cap\{\operatorname{Im}\zeta\ge0\}$, $|V|\le e^{-2a\operatorname{Im}\zeta}|\hat f|/\delta\le\|f\|_{L^1}/\delta=:M$. The rest of the
closed upper half-plane is the closed sector $\Sigma:=\{\phi_1\le\arg\zeta\le\pi-\phi_1\}$ with $\phi_1:=\arccos(\ell+\delta)\in(0,\frac\pi2)$; its opening $\pi-2\phi_1$ is $<\pi$. On $\Sigma$,
$|V(\zeta)|\le\|w\|_{L^1}e^{(t'-2a)|\zeta|}$ (exponential type), and $|V|\le M$ on $\partial\Sigma$. **Phragmén–Lindelöf theorem** [cited: E. M. Stein, R. Shakarchi, *Complex Analysis*,
Princeton 2003, Ch. 4, §3, Thm 3.4 and Exercise 9; E. C. Titchmarsh, *The Theory of Functions*, 2nd ed., OUP 1939, §5.61]: if $F$ is holomorphic in the interior of a sector of opening $\pi/\beta$,
continuous up to the boundary, $|F|\le M$ on the boundary, and $|F(\zeta)|\le Ce^{c|\zeta|^{\alpha}}$ with $\alpha<\beta$, then $|F|\le M$ in the sector. Here $\beta=\pi/(\pi-2\phi_1)>1=\alpha$. Apply it to
the scalar functions $\langle V(\zeta),h\rangle$, $|h|\le1$. Hence $|V|\le M$ on the closed upper half-plane.
(Self-contained proof of the case used: rotate $\Sigma$ to $\{|\arg z|\le\frac{\pi}{2\beta}\}$, fix $\alpha'\in(1,\beta)$ and $\epsilon>0$, and put $F_\epsilon(z):=F(z)e^{-\epsilon z^{\alpha'}}$ (principal branch).
On the sector, $\operatorname{Re}z^{\alpha'}\ge|z|^{\alpha'}\cos\frac{\alpha'\pi}{2\beta}>0$. So $|F_\epsilon|\le M$ on the boundary and $|F_\epsilon(z)|\to0$ as $|z|\to\infty$. The maximum principle on truncated sectors gives
$|F_\epsilon|\le M$; let $\epsilon\to0$.)

*Step 5 (Liouville).* Put $W(t):=w(t+2a)$, so that $V=\hat W$ and $\operatorname{supp}W\subset[-a,t'-2a]$. Split $W=W_-+W_+$ with $W_-:=W\mathbf 1_{(-\infty,0]}$ and $W_+:=W\mathbf 1_{(0,\infty)}$. For
$\operatorname{Im}\zeta\ge0$, $|\hat W_-(\zeta)|\le\|W_-\|_{L^1}$ (as $t\le0$ on its support). So $\hat W_+=V-\hat W_-$ is bounded on the closed upper half-plane. For $\operatorname{Im}\zeta\le0$,
$|\hat W_+(\zeta)|\le\|W_+\|_{L^1}$ (as $t\ge0$ on its support). So $\hat W_+$ is a bounded entire function, hence constant (Liouville, applied to $\langle\hat W_+,h\rangle$). Its restriction to $\mathbb R$
lies in $L^2(\mathbb R)$ (Plancherel), so the constant is $0$ and $W_+=0$ a.e. That is, $w=0$ a.e. on $(2a,\infty)$, and since $w=e$ on $[2a,\infty)$, $e=0$ a.e. on $(2a,\infty)$. $\square$

*Remarks.* (i) The proof uses only two facts: $(I+i\zeta A-L)^{-1}$ is bounded in a double sector around $\mathbb R$ of opening $>0$, and the time-independence of $L$. The second
is essential: for time-dependent $L(t)$ of Hölder class $<1$ the conclusion fails (constructor_B Prop 5.5). (ii) For $A\ge0$ injective the paper proves this with semigroup
methods. For indefinite $A$ the equation is forward–backward, there is no semigroup in either time direction, and the Fourier argument replaces it.

---

## 5. What is new (precise)

1. **Theorem A.** Real-analyticity in time of bounded solutions of the degenerate equation (1.1) for **every** bounded self-adjoint $A$, including the indefinite
   (forward–backward) case, when $\mathcal G$ satisfies (2.1). Explicit Cauchy-type bounds (2.2) whose constant $Q$ does not depend on $A$. NZ prove only $C^\infty$ with
   unspecified constants. Time-analyticity is classical for analytic semigroups and nondegenerate parabolic problems (for example T. Kato, K. Masuda, *Nonlinear
   evolution equations and analyticity I*, Ann. IHP Anal. Non Linéaire 3 (1986) 455–467). The point here is that the degenerate equation (1.1), which generates no semigroup
   when $A$ is indefinite, still has this property, with a radius independent of $A$.
2. **Corollaries B, B$'$, C.** Backward uniqueness (P134-Q2) for analytic $\mathcal G$ and every bounded self-adjoint $A$. This includes the bilinear $\mathcal G=B(x,x)$ of NZ Remark 1.1
   (small solutions, $\operatorname{ess\,sup}\|x_i\|<1/(48\|B\|)$) with indefinite kinetic $A$ and non-symmetric $B$. These are exactly the two obstructions listed in the open-problems
   section of the project paper. Previously known: $A\le0$ or closed range (any Lipschitz $\mathcal G$ with constant $<1$); $A\ge0$ injective with linear or self-adjoint-derivative $\mathcal G$.
3. **Theorem L.** Linear $\mathcal G$, any bounded self-adjoint $A$ (indefinite, non-injective), all weak $L^2_{loc}$ solutions. This extends paper Thm `thm:bu`(c).
4. **Structural consequence (§6.1).** A counterexample to Q2 under (1.2) must be flat at the extinction time, and $\mathcal G$ must fail (2.1) on every ball of radius
   $>\sup_{t\ge t'}\|x_1(t)\|$ (on every ball around $0$ if one solution is $0$). Its linearized coupling $P(t)$ is $C^\infty$ up to and including the extinction time, so the Hölder mechanism of constructor_B Prop 5.5 is unavailable.

Novelty status: none of 1–4 appears in NZ, in the project's `literature.md` sources (Miller 1973/74, Pliś, Del Santo–Prizzi), or in the openness block, which lists 0
citing works. **To be checked by the literature role**, especially for Theorem L (unique continuation for time-independent forward–backward equations).

---

## 6. Smooth counterexamples, and the remaining gap

### 6.1 Constraints on any $C^\infty$ counterexample [proved]
Let $\mathcal G$ satisfy (1.2) and let $x_1\neq x_2$ be bounded solutions with $x_1=x_2$ on $(t',\infty)$, where $t'$ is minimal. Put $e:=x_1-x_2$.
- (a) *Flat extinction.* $e\in C^\infty(0,\infty)$ (Theorem NZ) and $e=0$ on $(t',\infty)$, so $e^{(k)}(t')=0$ for every $k$. The project's transport counterexample has
  $\|x(t)\|=\frac{\sqrt3}2\varepsilon(1-t/t')^{1/\mu}$ (paper l. 501), i.e. it vanishes to finite order. So no nonlinearity satisfying (1.2) has a solution with this profile.
- (b) *Non-analyticity near the tail.* Let $r_*:=\sup_{t\ge t'}\|x_1(t)\|$. Then for every $r>r_*$, (2.1) fails on $\{\|z\|\le r\}$ for every choice of $C_{\mathcal G},\rho$. Indeed, by continuity
  there is $T<t'$ with $\|x_i(t)\|\le r$ for $t\ge T$, and Corollary B$'$ would give $x_1=x_2$ on $(T,\infty)$, contradicting the minimality of $t'$. In particular, if $x_2\equiv0$,
  then $r_*=0$ and $\mathcal G$ is not uniformly analytic on any ball around $0$. If both solutions are small ($\|x_i\|_\infty\le r$), (2.1) fails on $\{\|z\|\le r\}$.
- (c) *Smooth linearization.* $e$ solves $(Ae)'=-(I-P(t))e$ with $P(t):=\int_0^1D\mathcal G(x_2+\sigma e)\,d\sigma$, $\|P(t)\|\le\gamma$. By Theorem NZ and the chain rule,
  $P\in C^\infty((0,\infty);\mathcal L(\mathbb H))$, with $\|P^{(k)}(t)\|\le C_kt^{-k}$ on $(0,1)$ and bounded on $[1,\infty)$, and smooth through $t'$. The counterexample to ML in
  constructor_B Prop 5.5 uses a coupling that is only $C^\beta$ ($\beta<1$) at the extinction time, so that construction cannot arise here.

### 6.2 The smallest missing lemma
By 6.1(c), for $C^\infty$ $\mathcal G$ Q2 follows from:

> **Missing Lemma ML$_\infty$ [open].** Let $A$ be bounded self-adjoint and $P\in C^\infty((0,\infty);\mathcal L(\mathbb H))$ with $\sup_t\|P(t)\|\le\frac14$. If $e\in C^\infty\cap L^\infty(0,\infty;\mathbb H)$
> solves $(Ae)'=-(I-P(t))e$ and $e=0$ on $(t',\infty)$, then $e\equiv0$.

Known special cases: $P$ self-adjoint and $A\ge0$ injective (paper Lemma `lem:logconvex`: $P\in C^1$ self-adjoint, $\|P\|\le\gamma_1<1$, $\int\|P'\|<\infty$, all of which hold here); $P$ constant (Theorem L); $P$ real-analytic in $t$ with
$\|P^{(j)}(t)\|\le C\,j!\,(t/Q')^{-j}$. The last case is obtained by rerunning the proof of Theorem A for the linear nonautonomous equation, with the Leibniz rule in place of
Faà di Bruno [heuristic: not written out; for $P$ arising from analytic $\mathcal G$, Corollary B already covers it]. For $A\ge0$, ML$_\infty$ is implied by the $C^\infty$ case of
constructor_B's ML (restrict to $[a,t']$, where $e(t')=0$).
The **main gap** is non-analytic $C^\infty$ (or Gevrey) couplings with a non-self-adjoint part. There the frequency-function method breaks: the skew part gives
$N'\lesssim\gamma N^2$ (NOTE §5). And Fourier methods need time-independence.

### 6.3 Conjecture D (Dini threshold) [conjecture]
*Statement.* Let $A$ be bounded self-adjoint and let $\mathcal G$ be Lipschitz with constant $<1$, $\mathcal G(0)=0$, differentiable at $0$ with $\|\mathcal G(z)-D\mathcal G(0)z\|\le\beta(\|z\|)\|z\|$, $\beta\downarrow0$.
If $\int_0\beta(r)^2dr/r<\infty$, then no bounded nonzero solution of (1.1) vanishes identically after a finite time.
*Evidence.* (i) Proved for spirals (paper Prop `prop:smooth`, constructor_A Prop H). (ii) The project's ML counterexample (constructor_B Prop 5.5) and the modulated
construction (Prop V) sit exactly at $\beta(r)\sim(\log1/r)^{-1/2}$, where $\int\beta^2dr/r$ diverges logarithmically. (iii) If true, it excludes extinction for $C^{1,\alpha}$ $\mathcal G$
(where $\beta(r)\lesssim r^\alpha$), which would settle the $C^{1,\alpha}$ and $C^\infty$ versions of Q2 for the zero solution. It would not settle pairs of nonzero solutions.
No proof is attempted here.

### 6.4 Quasi-analytic classes [heuristic]
The proof of Theorem A uses analyticity only through the geometric series in Lemma R. Replacing $l!$ by a log-convex sequence $M_l$ of a quasi-analytic
Denjoy–Carleman class would need a composition estimate (closure of the class under composition) inside the Faà di Bruno sum, and the
corresponding identity theorem. This is plausible but **not attempted**. The direct analogue of Lemma R (bounding each $M_l$ and each factor separately) loses a factor of
order $(\log j)^l$ for $M_l=l!(\log l)^l$, so a finer composition estimate would be needed.

---

## 7. Numerics (evidence for arithmetic only) [numerical]
`code_A/check_constants.py` (runtime ≈ 25 s) checks:
$\zeta(3/2)=2.61238$; $\sum_{l\ge2}l^316^{-(l-2)}=9.9717\le10$; $\max_{k\ge2}(k/(k-1))^{2k-1}=8$ (at $k=2$) and $\sup_k(k/(k-1))^{2k-3}=e^2$ (not attained);
the step-$k$ constant $e^2[2/64+32(1.5625+1/64)/1600]=0.4641<0.5625$; the ratio $S(j,l)/(l^3\zeta^{l-1}j^{-2})\le0.263$ for all $2\le l\le j\le22$ (exhaustive); and
(Q1)–(Q4) for the formula for $Q$ on a grid of $(\varepsilon,\rho,C_{\mathcal G})$. No ODE simulations: the theorems are qualitative, and finite-dimensional
truncations are trivially backward unique (NOTE §5).

---

## 8. Claims ledger (constructor A)

| Claim | Statement | Tag | Where |
|---|---|---|---|
| F | Faà di Bruno in Taylor coefficients (Banach-valued) | [proved] | §1.1 |
| E, E′ | NZ energy device on a half-line, any sign of $A$; inequality (1.6) | [proved] (NZ `techlem`/`techcor` re-proved) | §1.2 |
| P | $\|z_a\|^2\le2I_a^{1/2}I_{a+1}^{1/2}$ | [proved] | §1.2 |
| S | composition sum $\le l^3\zeta^{l-1}j^{-2}$ | [proved]; [numerical] check $j\le22$ | §2.2 |
| A | analytic smoothing with (2.2), any bounded self-adjoint $A$ | [proved], conditional only on Theorem NZ [cited] | §2 |
| A-sharp | $t^{-k}k!$ scaling optimal up to constants ($A=M_s$, $\mathcal G=0$) | [proved] | §2 Remark (ii) |
| B, B$'$ | backward uniqueness for analytic $\mathcal G$; local version | [proved] | §3 |
| C | analytic-near-0 $\mathcal G$ incl. $B(x,x)$: small solutions, $r_1=1/(48\|B\|)$ | [proved] | §3 |
| L | linear $\mathcal G$, any bounded self-adjoint $A$, all weak $L^2_{loc}$ solutions | [proved] (Phragmén–Lindelöf [cited + proof sketch]) | §4 |
| 6.1 | flat extinction; non-analyticity near 0; $C^\infty$ linearized coupling | [proved] | §6.1 |
| ML$_\infty$ | $C^\infty$ non-self-adjoint couplings | [open] — main gap | §6.2 |
| D | Dini threshold for finite-time extinction | [conjecture] | §6.3 |
| QA | quasi-analytic extension of A/B | [heuristic] | §6.4 |
| — | smooth ($C^1$, $C^{1,\alpha}$, $C^\infty$) counterexample by a non-spiral mechanism | [failed]: not found; §6.1 lists the constraints any such example must satisfy | §6 |

Dependencies on cited results: Theorem NZ (qualitative $C^\infty$ smoothing and exponential decay of all derivatives, under (1.2), any bounded self-adjoint $A$) is used in Theorem A
(a priori finiteness of $I_k$, $N$; $z_k(T)\to0$; pointwise validity of (1.3)) and Corollaries B, B$'$, C. Phragmén–Lindelöf and Liouville are used in Theorem L. Nothing else is cited.

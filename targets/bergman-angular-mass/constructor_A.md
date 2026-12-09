STATUS (2026-12-09, constructor A, first pass): all [proved] claims are UNAUDITED. Main results:
- a direct linear-moment proof of the wide-sector bound, with explicit $\delta(\varepsilon)$ for $\varepsilon>83.70^\circ$ (A1, A2');
- $C_{00}\le5.0543$ and $C_0\le5.6114$ (A2, A4);
- a proof that linear-moment arguments cannot reach $\varepsilon\le30^\circ$ (A6);
- polynomial, locally univalent and half-plane numerics (B2, B3, C4, C5).

The Question stays open; the missing lemma is stated in §4.

# constructor_A — bergman-angular-mass (N062)

Curated by Paata Ivanisvili

Role: note-writer + constructor A (`targets/ROLES.md`). Every claim is tagged **[proved]** (complete argument written below,
awaiting hostile audit and blind reconstruction), **[conditional on X]**, **[numerical]** (evidence only) or **[failed]**.
Code and raw output are in `code_A/` (all runs: 1 thread, `nice 10`). Notation as in `NOTE.md` §2:
$\mu_f(E)=\int_{f^{-1}E}|f|\,dA$, $\Sigma_\varepsilon=\{|\arg w|<\varepsilon\}$, and
$\delta(\varepsilon)=\inf\{\mu_f(\Sigma_\varepsilon)/\|f\|_1: f\in L^1_a,\ f(0)=0,\ f\not\equiv0\}$.

Constants: $C_0=\sup\{\|f\|_1/\|\operatorname{Re}f\|_1: f\in L^1_a,\ \operatorname{Im}f(0)=0,\ f\not\equiv0\}$ (MS99/OS88), and
$C_{00}\le C_0$, the same supremum over $f(0)=0$. ($\operatorname{Re}f\equiv0$ forces $f$ to be an imaginary constant, so the
quotients are well defined.)

## 0. Results at a glance

| id | result | tag | novelty (§5) |
|----|--------|-----|--------------|
| A1 | $\delta(\varepsilon)\ge\frac{1-(2C_{00}-1)\cos\varepsilon}{2C_{00}(1-\cos\varepsilon)}$ for $\varepsilon\le\pi/2$, and $\delta(\varepsilon)\ge\max\big(\frac1{2C_{00}},\frac{|\cos\varepsilon|}{1+|\cos\varepsilon|}\big)$ for $\varepsilon\ge\pi/2$. This is a direct proof with no quasiconformal input. It gives exactly Huang's threshold $\pi/2-\arcsin\frac1{2C_0-1}$ with $C_{00}\le C_0$ in place of $C_0$. | [proved] §1.1 | method folklore-level; explicit statement NEW AS FAR AS WE CAN TELL |
| A2 | $C_{00}\le g(\alpha)=\frac{2(\alpha+1)\Gamma(\alpha)}{\Gamma(1+\alpha/2)^2}$ for every $\alpha>0$. Hence $C_{00}\le g(1.14)<5.0543$, and $C_{00}\le16/\pi$ in closed form. | [proved] §1.2 | technique KNOWN (Forelli–Rudin); constant NEW AS FAR AS WE CAN TELL |
| A2' | $\delta(\varepsilon)>0$ for every $\varepsilon>83.697^\circ$ (opening $>167.394^\circ$), with explicit $\delta$ (table §1.3), e.g. $\delta(\pi/2)\ge0.0989$ | [proved] §1.3 | NEW AS FAR AS WE CAN TELL (MS99 give no numbers) |
| A3 | The MS99 duality plus Hu93 give $\delta(\varepsilon)>0$ for $\varepsilon>\pi/2-\arcsin\frac1{2C_0-1}$, a threshold of at most $84.39^\circ$ after A4. The duality step is written out rigorously. | [conditional on Hu93; statement checked in Huang 1994 RIMS Thm 3, proof not seen] §1.5 | reading of MS99; KNOWN in substance |
| A4 | $C_0\le5.6114$ | [proved] §1.2 | NEW AS FAR AS WE CAN TELL |
| A5 | $C_{00}>\pi/2$ (rigorous); $C_{00}\ge2.1353$ (explicit polynomial, quadrature) | [proved] / [numerical] §1.6 | — |
| A6 | Linear-moment cap: arguments using only $\int f\,dA=0$ and the directional inequalities $\|f\|_1\le C_{00}\|\operatorname{Re}(e^{i\beta}f)\|_1$ cannot give anything for $\varepsilon\le30^\circ$ (rigorous), or for $\varepsilon\le70.7^\circ$ if $C_{00}\ge2.135$ (numerical LP) | [proved] / [numerical] §1.4 | NEW AS FAR AS WE CAN TELL |
| B1 | Half-plane transplantation: $\delta(\varepsilon)\le\delta_H(\varepsilon)$, the half-plane infimum. No nonzero $F\in L^1_a(H)$ omits a sector. $\int_HF\,dA=0$ automatically. | [proved] §2.1 | NEW AS FAR AS WE CAN TELL (elementary) |
| B2 | Polynomial minimisation: $\delta_n(45^\circ)\le0.0774$ at $n=128$ and $\delta_n(30^\circ)\le0.0343$ at $n=96$, still decreasing slowly. A power-law decay to 0 is disfavoured. Logarithmic decay to 0 is not excluded at 30°, and fits worse at 45° (weak evidence for $\delta(45^\circ)>0$). Explicit families are never below $0.084$ (30°) or $0.146$ (45°). | [numerical] §2.2–2.5 | no prior numerics found |
| C1 | $\delta_n(\varepsilon)>0$ for each $n$, $\delta_n\downarrow\delta(\varepsilon)$; uniformity in $n$ is the full problem | [proved] §3.1 | routine |
| C2 | $\mu_f(\Sigma_\varepsilon\cup-\Sigma_\varepsilon)\ge\frac{1/C_{00}-\cos\varepsilon}{1-\cos\varepsilon}\|f\|_1$. For real Taylor coefficients, $\mu_f(\pm i\Sigma_\varepsilon)\ge$ half of that. Both are nontrivial for $\varepsilon>78.59^\circ$. | [proved] §3.2 | NEW AS FAR AS WE CAN TELL (elementary) |
| C3 | Bounded $L^1$-doubling ($\|f\|_{L^1(\mathbb D)}\le M\|f\|_{L^1(r\mathbb D)}$) gives $\mu_f(\Sigma_\varepsilon)\ge\delta(\varepsilon,r,M)\|f\|_1$, non-explicitly | [proved] §3.3 | routine (MS99 normal-family remark) |
| C4 | $k$-valent: not resolved; the MS99 inputs that would need replacing are identified. Numerically, locally univalent maps $\int e^h$ with no critical points and sampled valence 2–3 (the re-checked 30° map is 2-valent off a set carrying 0.1% of the mass) reach $0.0958$ at 45° and $0.0452$ at 30°. That is 35% and 47% below the best explicit families of §2.4 (which include all univalent maps tested) and level with degree-25 polynomials, and it still decreases with $\deg h$. The polynomial optimisers' valence grows slowly with $n$ (3 at $n=32$, 8 at $n=96$). | [failed] (not proved) / [numerical] §3.4–3.5 | no prior numerics found |
| C5 | Real coefficients, sector around the real axis: real-polynomial minima agree with the complex ones to within 0.5% at odd degree, and exceed them by at most 1.8% at even degree $n\ge12$ (45°, $n\le32$). Symmetry gives no visible help. | [numerical] §3.6 | — |
| B3 | Probe of the half-plane lemma (L): $\delta_{H,21}(45^\circ)\le0.1788$, against $\delta_{21}(45^\circ)\le0.0989$ on the disk | [numerical] §4 | — |

## 1. Part (a): wide sectors

### 1.1 Theorem A1 (linear-moment bound)

**Theorem A1.** Let $f\in L^1_a$, $f(0)=0$, $f\not\equiv0$, and $c=\cos\varepsilon$.
(i) If $0<\varepsilon\le\pi/2$, then $\mu_f(\Sigma_\varepsilon)\ge\dfrac{1-(2C_{00}-1)c}{2C_{00}(1-c)}\|f\|_1$. This is positive iff
$\cos\varepsilon<\frac1{2C_{00}-1}$.
(ii) If $\pi/2\le\varepsilon<\pi$, then $\mu_f(\Sigma_\varepsilon)\ge\max\big(\frac1{2C_{00}},\frac{|c|}{1+|c|}\big)\|f\|_1$.
**[proved]**

*Proof.* Normalise $\|f\|_1=1$ and write $u=\operatorname{Re}f$, $u^\pm=\max(\pm u,0)$, $\phi=\arg f\in(-\pi,\pi]$ on $\{f\ne0\}$. Note that
$\{f=0\}$ is countable.

Step 1 (balance): $\int_{\mathbb D}f\,dA=0$. For $\rho<1$, $\int_0^{2\pi}f(\rho e^{it})\,dt=2\pi f(0)=0$, so $\int_{|z|<R}f\,dA=0$ for $R<1$.
Let $R\to1$ (dominated convergence, $f\in L^1$). Hence $\int u^+=\int u^-=\frac12\|u\|_1$.

Step 2: $\|u\|_1\ge1/C_{00}$ by definition of $C_{00}$ ($C_{00}<\infty$ by A2). So $\int u^+=\int u^-\ge\frac1{2C_{00}}$.

Step 3 (case (i)): split $\mathbb D$ into $E_1=\{|\phi|<\varepsilon\}$, $E_2=\{\varepsilon\le|\phi|\le\pi/2\}$, $E_3=\{|\phi|>\pi/2\}$, with
masses $m_j=\int_{E_j}|f|$, so $m_1+m_2+m_3=1$ and $m_1=\mu_f(\Sigma_\varepsilon)$.
- On $E_1$: $u^+\le|f|$. On $E_2$: $u^+=|f|\cos\phi\le c|f|$. On $E_3$: $u^+=0$ and $u^-\le|f|$. On $E_1\cup E_2$: $u^-=0$.
- Hence $\frac1{2C_{00}}\le\int u^+\le m_1+c\,m_2$ and $\frac1{2C_{00}}\le\int u^-\le m_3$.
- Therefore $m_2\le1-m_1-\frac1{2C_{00}}$. Since $c\ge0$, $\frac1{2C_{00}}\le m_1+c(1-m_1-\frac1{2C_{00}})$, which rearranges to the claim.

Step 3' (case (ii)): let $m=\mu_f(\Sigma_\varepsilon)$. Then $\int u^+\le\int_{\{|\phi|<\pi/2\}}|f|\le m$, so $m\ge\frac1{2C_{00}}$. Also, on
$\{|\phi|\ge\varepsilon\}$ we have $u\le c|f|<0$. So $\int u^-\ge|c|(1-m)$, while $\int u^-=\int u^+\le m$; hence $m\ge\frac{|c|}{1+|c|}$. $\square$

*Remarks.*
- The inputs are only Step 1 and the inequality $\|\operatorname{Re}f\|_1\ge\|f\|_1/C_{00}$.
- The bound is the value of the linear program in the masses $(m_1,m_2,m_3)$ and is attained by the three-atom measure
  ($\frac1{2(1+c)}$ at each of $\pm\varepsilon$ and $\frac{c}{1+c}$ at $\pi$) when $C_{00}$ takes its extreme value. Using all rotations
  $e^{i\beta}f$ improves the threshold by less than $0.05^\circ$ (§1.4).
- Comparison with Hu93: since $\arccos x=\pi/2-\arcsin x$, the condition $\cos\varepsilon<\frac1{2C_{00}-1}$ is
  $\varepsilon>\pi/2-\arcsin\frac1{2C_{00}-1}$. This is Huang's range read through the MS99 duality (§1.5), with $C_0$ replaced by
  $C_{00}\le C_0$. So A1 recovers that range **unconditionally**, with an explicit $\delta$.

### 1.2 Explicit upper bounds for $C_{00}$ and $C_0$

For $\alpha\ge0$ let $K_\alpha(z,w)=\dfrac{(\alpha+1)(1-|w|^2)^\alpha}{\pi(1-z\bar w)^{2+\alpha}}$ and
$P_\alpha h(z)=\int_{\mathbb D}K_\alpha(z,w)h(w)\,dA(w)$. The integral converges absolutely for $h\in L^1$, since
$|K_\alpha(z,w)|\le\frac{\alpha+1}{\pi(1-|z|)^{2+\alpha}}$.

**Lemma 1.2 (reproducing formulas).** For $f\in L^1_a$, $\alpha\ge0$ and $z\in\mathbb D$: $P_\alpha f(z)=f(z)$ and
$P_\alpha\bar f(z)=\overline{f(0)}$. **[proved]**

*Proof.*
- Fix $z$. Then $(1-z\bar w)^{-2-\alpha}=\sum_{n\ge0}c_n z^n\bar w^n$ with $c_n=\frac{(2+\alpha)_n}{n!}$, uniformly in $w\in\mathbb D$.
- Write $f(w)=\sum a_mw^m$. On the circle $|w|=\rho<1$:
  $\int_0^{2\pi}\bar w^nf(w)\,dt=2\pi a_n\rho^{2n}$ and $\int_0^{2\pi}\bar w^n\overline{f(w)}\,dt=2\pi\bar a_0\delta_{n0}$.
- For $R<1$ all series converge absolutely and uniformly on $|w|\le R$, so
  $\int_{|w|<R}K_\alpha(z,w)f(w)\,dA(w)=2(\alpha+1)\sum_n c_na_nz^n\int_0^R(1-\rho^2)^\alpha\rho^{2n+1}d\rho$.
- As $R\to1$, the $n$-th term tends to $c_na_nz^n(\alpha+1)B(n+1,\alpha+1)=a_nz^n$, and is bounded by $|a_nz^n|$, which is summable.
  So the limit is $f(z)$.
- The left side tends to $P_\alpha f(z)$, since $K_\alpha(z,\cdot)f\in L^1$.
- The same computation with $\bar f$ keeps only $n=0$, giving $2(\alpha+1)\bar a_0\int_0^1(1-\rho^2)^\alpha\rho\,d\rho=\overline{f(0)}$. $\square$

**Lemma 1.3 ($L^1$ norm of the kernel).** For $\alpha>0$ and $w\in\mathbb D$,
$$\int_{\mathbb D}|K_\alpha(z,w)|\,dA(z)=(\alpha+1)\,{}_2F_1\!\big(1-\tfrac\alpha2,1-\tfrac\alpha2;2;|w|^2\big)\ \nearrow\ \frac{(\alpha+1)\Gamma(\alpha)}{\Gamma(1+\alpha/2)^2}=\frac{g(\alpha)}2\quad(|w|\to1).$$
**[proved]**

*Proof.*
- Put $a=1+\alpha/2$, so $|1-z\bar w|^{-2-\alpha}=|(1-z\bar w)^{-a}|^2$ and $(1-z\bar w)^{-a}=\sum_n\frac{(a)_n}{n!}\bar w^nz^n$.
- Orthogonality, $\int_{\mathbb D}z^n\bar z^m\,dA=\frac{\pi}{n+1}\delta_{nm}$, gives
  $\int_{\mathbb D}|1-z\bar w|^{-2-\alpha}dA(z)=\pi\sum_n\frac{(a)_n^2}{(n!)^2(n+1)}|w|^{2n}=\pi\,{}_2F_1(a,a;2;|w|^2)$.
  This is first on $|z|<R$ (absolute convergence), then $R\to1$ by monotone convergence.
- Euler's transformation ${}_2F_1(a,b;c;x)=(1-x)^{c-a-b}{}_2F_1(c-a,c-b;c;x)$ with $c-a-b=-\alpha$ cancels the factor
  $(1-|w|^2)^\alpha$, which gives the formula.
- The series of ${}_2F_1(1-\frac\alpha2,1-\frac\alpha2;2;x)$ has coefficients $\frac{((1-\alpha/2)_n)^2}{(2)_nn!}\ge0$. So it is
  non-decreasing on $[0,1)$ and its supremum is its value at $x=1$.
- By Gauss's theorem (valid since $2-2(1-\frac\alpha2)=\alpha>0$), that value is $\frac{\Gamma(2)\Gamma(\alpha)}{\Gamma(1+\alpha/2)^2}$. $\square$

**Theorem A2.** $C_{00}\le g(\alpha)$ for every $\alpha>0$. Consequently: $g(2)=6$; $g(1)=16/\pi=5.0930$; and the minimum
$g(\alpha^*)=5.054226\ldots$ is attained at $\alpha^*=1.140780\ldots$, the root of
$\frac1{\alpha+1}+\psi(\alpha)-\psi(1+\frac\alpha2)=0$. Also $g(1.14)=5.0542274\ldots<5.0543$ (30-digit evaluation of the
closed form, `kernel_bounds.out`). **[proved]**

*Proof.*
- Let $f(0)=0$ and $u=\operatorname{Re}f$. Lemma 1.2 gives $P_\alpha(2u)=P_\alpha f+P_\alpha\bar f=f$.
- By Tonelli and Lemma 1.3, $\|f\|_1\le2\int|u(w)|\int|K_\alpha(z,w)|\,dA(z)\,dA(w)\le g(\alpha)\|u\|_1$. $\square$

**Theorem A4.** For $\alpha>0$ and $0<s<1$, let $\Phi_\alpha(r)=2(\alpha+1){}_2F_1(1-\frac\alpha2,1-\frac\alpha2;2;r^2)$. Then
$C_0\le\max\{g(\alpha),\,\Phi_\alpha(s)+s^{-2}\}$. With $\alpha=0.69$, $s=0.84$ this gives $C_0\le5.6114$; the two terms are
$g(0.69)=5.58677\ldots$ and $\Phi_{0.69}(0.84)+0.84^{-2}=5.61133\ldots$ (30-digit evaluation, asserted in `kernel_bounds.py`). **[proved]**

*Proof.*
- If $f(0)=a\in\mathbb R$, Lemma 1.2 gives $P_\alpha(2u)=f+a$.
- By the mean value property, $a=u(0)=\frac1{\pi s^2}\int_{|w|<s}u\,dA$.
- So $\|f\|_1\le\|P_\alpha(2u)\|_1+\pi|a|\le\int|u(w)|\big(\Phi_\alpha(|w|)+s^{-2}\mathbf 1_{|w|<s}\big)dA(w)$.
- Finally, $\Phi_\alpha$ is non-decreasing with supremum $g(\alpha)$ (Lemma 1.3). $\square$

Sanity check (not part of the proof): direct quadrature of $\int|2K_\alpha(\cdot,w)|\,dA$ agrees with the closed form to 8 digits
for $\alpha\in\{0.5,1.14,2\}$ and $|w|\in\{0,0.5,0.9\}$ (`kernel_bounds.out`).

### 1.3 Explicit range (A2')
By Theorems A1 and A2, and since the A1 bound decreases in $C_{00}$: $\delta(\varepsilon)>0$ for every
$\varepsilon>\varepsilon_A=\arccos\frac1{2\cdot5.0543-1}=83.6970^\circ$, i.e. every sector of opening $>167.394^\circ$. **[proved]**

Explicit values of the A1 bound with $C=5.0543$:

| $\varepsilon$ | 84° | 85° | 86° | 88° | 90° | 100° | 120° | 150° | 179° |
|---|---|---|---|---|---|---|---|---|---|
| $\delta(\varepsilon)\ge$ | 0.0053 | 0.0223 | 0.0388 | 0.0699 | 0.0989 | 0.1479 | 0.3333 | 0.4641 | 0.49996 |

The upper bound $\delta(\varepsilon)\le\varepsilon/\pi$ (test $f=z$) gives 0.5 at 90°. The polynomial numerics give
$\delta(90^\circ)\le0.384$ (§2.3).

### 1.4 The linear-moment cap (A6)
Let $\nu_f=(\arg f)_*(|f|\,dA)/\|f\|_1$, a probability measure on $\mathbb T$. The linear information used in §1.1 is:
- (L1) $\int e^{i\phi}d\nu_f=0$;
- (L2) $\int|\cos(\phi+\beta)|\,d\nu_f\ge1/C_{00}$ for all $\beta$, which is $\|f\|_1\le C_{00}\|\operatorname{Re}(e^{i\beta}f)\|_1$ since $e^{i\beta}f(0)=0$.

Let $M(\varepsilon)=\max\{\min_\beta\int|\cos(\phi+\beta)|d\nu:\ \nu\text{ a probability measure on }\{|\phi|\ge\varepsilon\},\ \int e^{i\phi}d\nu=0\}$. If
$M(\varepsilon)\ge1/C_{00}$, some measure satisfies (L1) and (L2) with $\nu(\Sigma_\varepsilon)=0$. Then no argument that uses only
(L1) and (L2) can prove $\delta(\varepsilon)>0$.

- **$M\le2/\pi$, and $M(\varepsilon)=2/\pi$ for $\varepsilon\le\pi/6$. [proved]**
  - Averaging $\int|\cos(\phi+\beta)|d\nu$ over $\beta$ gives $2/\pi$ for every $\nu$, so $M\le2/\pi$.
  - Let $\nu$ be uniform on the three arcs $[\frac\pi6,\frac\pi2]$, $[\frac{5\pi}6,\frac{7\pi}6]$, $[\frac{3\pi}2,\frac{11\pi}6]$.
  - Their centres are equally spaced, so $\nu$ is balanced.
  - Modulo $\pi$ the arcs tile $[-\frac\pi6,\frac{5\pi}6]$, so $\int|\cos(\phi+\beta)|d\nu=2/\pi$ for all $\beta$.
  - $\nu$ vanishes on $\Sigma_{\pi/6}$.
- Since $C_{00}\ge\pi/2$ (A5), **(L1)+(L2) can never give $\delta(\varepsilon)>0$ for $\varepsilon\le30^\circ$ (opening
  $\le60^\circ$), whatever the true value of $C_{00}$. [proved]**
- $M(\varepsilon)\le\frac{2\cos\varepsilon}{1+\cos\varepsilon}$ for $\varepsilon<\pi/2$ (the $\beta=0$ constraint; proof of A1). **[proved]**
- LP values (discretised, 720 atoms × 720 directions; `linear_cap.out`) **[numerical]**:

| $\varepsilon$ | ≤30° | 40° | 50° | 60° | 70° | 75° | 80° | 84° | 88° |
|---|---|---|---|---|---|---|---|---|---|
| $M(\varepsilon)$ | 0.6366 | 0.6349 | 0.6204 | 0.5774 | 0.4790 | 0.3972 | 0.2914 | 0.1882 | 0.0674 |

  So the threshold below which (L1)+(L2) say nothing is $\varepsilon_{\rm lin}(C)$:
  - $58.2^\circ$ for $C=1.703$;
  - $70.7^\circ$ for $C=2.135$ (our numerical lower bound for $C_{00}$);
  - $83.66^\circ$ for $C=5.0543$ (vs $83.70^\circ$ from A1 with $\beta=0$ only).

  Conclusion: with the true constant the linear-moment method cannot go below about $70^\circ$. Smaller sectors need input that
  is genuinely nonlinear in $f$, and Ex. 4.3 of MS99 shows it must also be specific to $p=1$.

### 1.5 The duality route made rigorous (A3)
**Proposition A3.** Assume Huang's theorem exactly as quoted in MS99 (p. 95): if $\pi/2<\theta<\theta_H:=\pi/2+\arcsin\frac1{2C_0-1}$
and $\kappa$ is bounded measurable with $\kappa(z)\in\Sigma_\theta\cup\{0\}$ a.e., then $\kappa$ is extremal iff
$\kappa=k\bar f/|f|$ with $k\in[0,1)$, $f\in L^1_a$. Then $\delta(\varepsilon)>0$ for all $\varepsilon>\pi/2-\arcsin\frac1{2C_0-1}$.
With A4 this is $\varepsilon>84.39^\circ$. With the OS88 range $\arctan\frac1{2C_0}$ in place of $\arcsin$ it is $\varepsilon>84.91^\circ$,
an explicit $\eta$ in MS99 (1.2). **[conditional on Hu93 as quoted]**

*Proof.* Suppose $\delta(\varepsilon)=0$ with $\pi-\varepsilon<\theta_H$. Pick $f_n$ with $f_n(0)=0$, $\|f_n\|_1=1$ and
$\mu_{f_n}(\Sigma_\varepsilon)<2^{-n}$.

(1) $f_n\to0$ locally uniformly.
- $|f(z)|\le\frac{\|f\|_1}{\pi(1-|z|)^2}$ (sub-mean value property on $D(z,1-|z|)$), so $(f_n)$ is a normal family.
- Let $f$ be a locally uniform subsequential limit. Since $\Sigma_\varepsilon$ is open, $\liminf\mathbf 1_{\Sigma_\varepsilon}(f_n)|f_n|\ge\mathbf 1_{\Sigma_\varepsilon}(f)|f|$
  pointwise. Fatou then gives $\mu_f(\Sigma_\varepsilon)=0$.
- If $f\not\equiv0$, then $f(0)=0$ and the open mapping theorem give $\mu_f(\Sigma_\varepsilon)>0$. So $f\equiv0$.

(2) Choose annuli.
- Set $s_0=\frac12$. Given $s_{j-1}$, pick $n_j$ with $\int_{|z|\le s_{j-1}}|f_{n_j}|<2^{-j-1}$ (by (1)).
- Then put $r_j=s_{j-1}$ and pick $s_j\in(r_j,1)$ with $\int_{|z|\ge s_j}|f_{n_j}|<2^{-j-1}$.
- The annuli $A_j=\{r_j<|z|<s_j\}$ are disjoint, and $\int_{\mathbb D\setminus A_j}|f_{n_j}|<2^{-j}$.

(3) Build $\kappa$.
- Let $g_j=-f_{n_j}$ and $B_j=A_j\cap\{|\arg g_j|\le\pi-\varepsilon\}$. Define $\kappa=\frac12\bar g_j/|g_j|$ on $B_j$ and $\kappa=0$
  elsewhere, in particular on $|z|<\frac12$.
- Then $\kappa$ takes values in $\frac12\overline{\Sigma_{\pi-\varepsilon}}\cup\{0\}$ and $\|\kappa\|_\infty=\frac12$.
- We have $\int_{B_j}|g_j|\ge1-2^{-j}-\mu_{f_{n_j}}(\Sigma_\varepsilon)$, because $\{|\arg g_j|>\pi-\varepsilon\}=\{f_{n_j}\in\Sigma_\varepsilon\}$.
- Also $|\int_{\mathbb D\setminus A_j}\kappa g_j|\le2^{-j-1}$.
- So $\int\kappa g_j\to\frac12=\|\kappa\|_\infty$, while $g_j\to0$ locally uniformly and $\|g_j\|_1=1$: condition (2) of
  [HKRS; MS99 Thm 1.2] holds, and $\kappa$ is extremal.

(4) Contradiction.
- Choose $\theta\in(\max(\pi-\varepsilon,\pi/2),\theta_H)$; then $\kappa\in\Sigma_\theta\cup\{0\}$.
- Huang's theorem gives $\kappa=k\bar f/|f|$ with $k=\|\kappa\|_\infty=\frac12$, so $|\kappa|=\frac12$ a.e.
- But $\kappa=0$ on $|z|<\frac12$. $\square$

*Comparison.* Unconditionally, A1 gives the same threshold with $C_{00}$ in place of $C_0$: $83.70^\circ$ vs $84.39^\circ$. So
A3 adds nothing beyond A1 except the link to the literature. We did not see the text of Hu93 (and OS88 is behind a paywall
for us). The quoted ranges are taken from MS99.

### 1.6 Lower bounds for $C_{00}$ (A5)
- $f=iz$: $\|z\|_1=2\pi/3$ and $\|\operatorname{Im}z\|_1=4/3$, so $C_{00}\ge\pi/2$. **[proved]**
- $C_{00}>\pi/2$. **[proved]** Let $f_t=i(z-tz^3)$, $N(t)=\|f_t\|_1$ and $D(t)=\|\operatorname{Re}f_t\|_1=\int|y-t\operatorname{Im}z^3|$.
  - $N$ is even in $t$ to first order: $N'(0)=-\int|z|\operatorname{Re}z^2\,dA=0$. So $N(t)=\frac{2\pi}3+O(t^2)$.
  - $D$ is convex. Its derivative at $0$ exists (the set $\{y=0\}$ is null) and equals
    $-\int\operatorname{sgn}(y)\operatorname{Im}z^3=-\int_0^1r^4dr\int_0^{2\pi}\operatorname{sgn}(\sin t)\sin3t\,dt=-\frac15\cdot\frac43$.
  - Hence $N/D=\frac\pi2(1+\frac t5+o(t))$.
- $t=\frac13$ gives the ratio $1.70312$. **[numerical]** (fine-grid quadrature of an explicit smooth integrand, `c00_lower.out`)
- Polynomial maximisation of $\|p\|_1/\|\operatorname{Re}p\|_1$ over $p(0)=0$, $\deg p\le n$ **[numerical]**:

  | $n$ | 2 | 3 | 4 | 6 | 8 | 12 | 16 |
  |---|---|---|---|---|---|---|---|
  | ratio | 1.6641 | 1.7807 | 1.7902 | 1.9121 | 1.9921 | 2.0893 | 2.1354 |

  Coarse and fine grids agree to $10^{-5}$. The maximisers are essentially odd, $i\sum_{k\text{ odd}}c_kz^k$ with $|c_k|$ comparable,
  and the sequence is still increasing. So the true $C_{00}$ is at least $2.135$ and the gap to the upper bound $5.0543$ is real.
  Narrowing it would move $\varepsilon_A$ down to at most about $70.7^\circ$ (cap A6), not further.

## 2. Part (b): counterexample search

### 2.1 Half-plane model (B1)
Let $H=\{\operatorname{Re}\zeta>0\}$, $L^1_a(H)$ the integrable analytic functions on $H$, and
$\delta_H(\varepsilon)=\inf\{\mu_F(\Sigma_\varepsilon)/\|F\|_{L^1(H)}:F\in L^1_a(H)\setminus\{0\}\}$.

**Proposition B1.** (a) $\int_HF\,dA=0$ for every $F\in L^1_a(H)$. (b) $\delta(\varepsilon)\le\delta_H(\varepsilon)$. (c) No
$F\in L^1_a(H)\setminus\{0\}$ omits an open sector $\{|\arg w-\theta_0|<\varepsilon\}$, $\varepsilon>0$. **[proved]**

*Proof.*

(a)
- Let $I(x)=\int_{\mathbb R}F(x+iy)\,dy$. By Fubini it is defined, with absolute convergence, for a.e. $x>0$, and $\int_0^\infty|I|\le\|F\|_1$.
- For such $x_1<x_2$, apply Cauchy's theorem on the rectangles $[x_1,x_2]\times[-R,R]$. The horizontal sides tend to $0$ along a
  sequence $R_k\to\infty$, because $\int_{\mathbb R}\int_{x_1}^{x_2}|F|<\infty$. So $I(x_1)=I(x_2)$.
- A constant function that is integrable on $(0,\infty)$ vanishes.

(b)
- Given $F$, let $F_t(z)=F((1-z)/t)-F(1/t)$ for $z\in\mathbb D$. Since $(1-z)/t$ ranges over $D(1/t,1/t)\subset H$, $F_t$ is
  analytic with $F_t(0)=0$.
- Mean value on $D(R,R/2)$: $|F(R)|\le\frac4{\pi R^2}\int_{|\zeta|>R/2}|F|=o(R^{-2})$. Hence $c_t:=F(1/t)=o(t^2)$.
- In the variable $\zeta=(1-z)/t$, $dA(z)=t^2dA(\zeta)$. This gives
  $t^{-2}\|F_t\|_{L^1(\mathbb D)}=\int_{D(1/t,1/t)}|F-c_t|\,dA\to\|F\|_{L^1(H)}$.
- Similarly $t^{-2}\mu_{F_t}(\Sigma_\varepsilon)\to\mu_F(\Sigma_\varepsilon)$. Use dominated convergence: the integrands differ only by $|c_t|$,
  or where $F$ and $F-c_t$ lie on different sides of $\partial\Sigma_\varepsilon$, and $\mu_F(\partial\Sigma_\varepsilon)=0$.
- So the ratio of $F_t$ tends to that of $F$.

(c)
- Suppose $F\ne0$ omits $\Sigma_\varepsilon$ (after a rotation). If $F$ vanished somewhere, it would map a neighbourhood of that zero onto a
  neighbourhood of $0$, which meets $\Sigma_\varepsilon$. So $F$ has no zeros and $-F$ takes values in $\{|\arg w|\le\pi-\varepsilon\}$.
- Put $G=(-F)^\gamma$ with $\gamma=\frac\pi{2(\pi-\varepsilon)}$ (principal branch). Then $\operatorname{Re}G\ge0$.
- If $G$ were constant, $F$ would be a nonzero constant, which is not in $L^1(H)$. Otherwise $\operatorname{Re}G$ is a positive harmonic
  function on $H$.
- By the Herglotz representation, $\operatorname{Re}G(\zeta)\ge c\,\frac{\operatorname{Re}\zeta}{|\zeta|^2+T^2}$ for some $c,T>0$.
- Hence $|F|\ge c'\big(\frac{\operatorname{Re}\zeta}{|\zeta|^2+T^2}\big)^{1/\gamma}$, and in polar coordinates the integral of this diverges
  at $\infty$, because $1/\gamma=2(\pi-\varepsilon)/\pi<2$. $\square$

*Consequences.*
- A counterexample sequence in $\mathbb D$ must degenerate (MS99 p. 96).
- By (b), any half-plane counterexample transplants. The half-plane problem has no normalisation and the affine symmetry
  $F\mapsto F(a\zeta+ib)$, $a>0$, $b\in\mathbb R$. So it is the natural "one-scale, one-boundary-point" model.
- By (c), mass can only *nearly* avoid the sector.
- We did not prove $\delta_H\le\delta$.

### 2.2 Numerical method (B2)
- **Objective.** $\delta_n(\varepsilon)=\inf\{\mu_p(\Sigma_\varepsilon)/\|p\|_1:\deg p\le n,\ p(0)=0\}$, minimised over the complex coefficients.
- **Grid.** Gauss–Legendre in $r$ (weight $r$) × trapezoid in $t$; $(n_r,n_t)=(\max(64,3n),\max(256,8n))$.
- **Smoothing.** The sector indicator is smoothed by a logistic function of $(\operatorname{Re}p/|p|-\cos\varepsilon)/\tau$, with
  continuation $\tau=0.3\to0.01$.
- **Optimiser.** L-BFGS with an analytic gradient (checked against finite differences to $2\cdot10^{-10}$), random restarts, and
  warm starts from degree $n-1$. Degrees $>32$ (`sector_min_hi.py`) are warm-started from the previous best plus perturbations.
- **Reported value.** The **sharp** ratio of the final polynomial on a $2\times$ finer grid. So each entry is the exact ratio of an
  explicit polynomial (coefficients in the JSON files) up to quadrature error. The error is about $10^{-3}$ relative: at $n=1$
  the method returns $0.16797$ against the exact $1/6$ at $30^\circ$, which is pure grid discretisation of the sector edge.

### 2.3 Polynomial minima **[numerical]**
Upper bounds for $\delta_n(\varepsilon)$: running minimum over degrees $\le n$, rounded up; the uniform value is $\varepsilon/\pi$ ($f=z$).
Re-evaluation of the $n=64$ (45°) and $n=96$ (30°) optimisers on an independent $800\times4096$ grid (Horner evaluation)
reproduces $0.08277$ and $0.03427$ (vs $0.03425$). So the optimiser is not exploiting the quadrature.

| $n$ | 1 | 2 | 4 | 8 | 16 | 24 | 32 | 40 | 48 | 64 | 80 | 96 | 112 | 128 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 30° | .1680 | .1398 | .1002 | .0698 | .0519 | .0457 | .0423 | .0402 | .0387 | .0366 | .0352 | .0343 | — | — |
| 45° | .2500 | .2186 | .1699 | .1299 | .1054 | .0964 | .0917 | .0882 | .0859 | .0828 | .0808 | .0793 | .0782 | .0774 |
| 60° | .3321 | .3022 | .2523 | .2100 | .1843 | .1742 | .1690 | — | — | — | — | — | — | — |
| 90° | .5000 | .4767 | .4421 | .4141 | .3914 | .3842 | — | — | — | — | — | — | — | — |

Rigorous lower bounds for comparison (A1): $\delta(90^\circ)\ge0.0989$; nothing below $83.7^\circ$.

**Extrapolation** (`extrap.py`, least squares over $n\ge8$; `extrap.out`). Four models were fitted.

| model | 30° ($n\le96$): fitted limit, rms residual | 45° ($n\le128$): fitted limit, rms residual |
|---|---|---|
| $d+an^{-p}$ | $d=0.029$ ($p=0.81$), $3.9\cdot10^{-4}$ | $d=0.069$ ($p=0.72$), $3.5\cdot10^{-4}$ |
| $d+a/\log n$ | $d=0.003$, $5.9\cdot10^{-4}$ | $d=0.037$, $5.4\cdot10^{-4}$ |
| $an^{-p}$ (limit 0) | 0, $1.6\cdot10^{-3}$ | 0, $2.7\cdot10^{-3}$ |
| $a(\log n)^{-q}$ (limit 0) | 0 ($q=0.94$), $6.4\cdot10^{-4}$ | 0 ($q=0.63$), $1.1\cdot10^{-3}$ |

The optimiser noise is about $4\cdot10^{-4}$, and the quadrature error is far smaller ($\sim3\cdot10^{-5}$ absolute at 30°).
- A **power-law decay to 0 is disfavoured**: its residuals are 4–7× the noise level.
- At 30°, **logarithmic decay to 0 fits about as well as a positive limit**. At 45° it fits about 3× worse than the
  positive-limit models.
- Only the computed values are bounds: $\delta(30^\circ)\le0.0343$ and $\delta(45^\circ)\le0.0774$, up to quadrature error. The fitted limits
  are guesses, and the fits cannot establish positivity.

**Structure of the optimisers** (`analyse_opt.out` for $n=32$, `analyse_opt_hi.out` for the larger degrees):

| optimiser | zeros in $\mathbb D$ | critical points in $\mathbb D$ (min modulus) | sampled valence | mass in $\lvert z\rvert>0.9$ / $>0.99$ |
|---|---|---|---|---|
| 45°, $n=32$ | 1 | 16 (0.761) | 3 | 0.39 / 0.05 |
| 45°, $n=64$ | 3 | 41 (0.738) | 6 | 0.42 / 0.07 |
| 30°, $n=32$ | 1 | 18 (0.725) | 4 | 0.42 / 0.06 |
| 30°, $n=96$ | 4 | 68 (0.724) | 8 | 0.49 / 0.09 |
| 60°, $n=32$ | 1 | 18 (0.764) | 4 | 0.37 / 0.05 |
| 90°, $n=24$ | 1 | 15 (0.807) | 4 | 0.31 / 0.04 |

"Sampled valence" is $\max_w\#\{p=w\}\cap\mathbb D$ over 400 sampled values $w=p(z_0)$, a lower bound for the valence.
- **Mass drifts to the boundary, and valence grows, as $n$ grows.**
- **Coefficients.** $|c_k|$ has a smooth envelope peaking at $k\approx9$–$13$, so these are smooth "folded" functions, not
  boundary-singular ones.
- **Angular profile.** The mass histogram of $\arg p$ is nearly flat outside $\Sigma_\varepsilon$, with a surplus just outside the edges
  $\pm\varepsilon$ and a deficit inside.
- **Image curves** (`sector_min_eps45.png`). The curves $p(re^{it})$ for $r\ge0.8$ fold back near the sector, so each crossing of
  $\Sigma_\varepsilon$ happens where $|p|$ is relatively small. This is the mechanism predicted in NOTE §4(C).
- **Wide sectors.** At $90^\circ$ and $60^\circ$ the mass histograms peak just outside the sector edges: bins $[90^\circ,120^\circ]$ at
  $90^\circ$ (17.8% each side) and $[60^\circ,90^\circ]$ at $60^\circ$ (20.1% each side). This is the numerical shadow of the A1 extremal
  configuration, with atoms at $\pm\varepsilon$ and at $\pi$.

### 2.4 Explicit families **[numerical]**
`families.py` / `families.out`. Each ratio is minimised over rotations $e^{i\beta}f$. Singular families are integrated in polar
coordinates centred at the singular point with graded radii. The balance check $|\int f|/\|f\|_1\le2\cdot10^{-4}$ holds in every
row (max $1.3\cdot10^{-4}$).

| family (parameters scanned) | min ratio 30° | 45° | 60° | 90° |
|---|---|---|---|---|
| spirals $(1-z)^{-(\gamma+i\lambda)}-1$, $z(1-z)^{-(\gamma+i\lambda)}$, $\gamma\in[0.5,1.95]$, $\lambda\in[0,8]$ | 0.0890 | 0.1466 | 0.2776 | 0.4647 |
| spirallike Koebe $z(1-z)^{-2e^{i\psi}\cos\psi}$ and powers 1–3 | 0.1289 | 0.2056 | 0.2915 | 0.4740 |
| lacunary $\sum_{k\le K}2^{ks}e^{i\theta_k}z^{2^k}$, $K\le7$ | 0.1393 | 0.2153 | 0.3024 | 0.4827 |
| powers of univalent maps: $(((1+z)/(1-z))^\gamma-1)^m$, $(z(1-z)^{-\gamma})^m$, $m\le6$; strip map$^m$, $m\le8$ | 0.1122 | 0.2135 | 0.3020 | 0.4783 |
| boundary-concentrated $1-((1+z)/(1-z))^\gamma$ (+ variants), $\gamma\le1.9$ | 0.0846 | 0.1674 | 0.2776 | 0.4654 |
| random polynomials, degree 64 | 0.1518 | 0.2389 | 0.3219 | 0.4947 |
| **polynomial optimisers (§2.3)** | **0.0343** | **0.0774** | **0.1690** | **0.3842** |

- Large twist $\lambda$ (spirals), lacunarity and randomness all drive the ratio *up*, to the uniform value $\varepsilon/\pi$: fast
  rotation of $\arg f$ equidistributes it.
- Powers $g^m$ of univalent maps behave like their base map.
- The best boundary-concentrated maps, with large values in $\{|\arg w-\pi|<\gamma\pi/2\}$, stay above $0.084$ at $30^\circ$. The
  constant part of $f$, which balances $\int f=0$, sits in $\Sigma_\varepsilon$.

### 2.5 Verdict for (b)
- **No family or optimiser shows the ratio tending to 0 at a fixed $\varepsilon<\pi/2$.** **[numerical]**
- The polynomial minima are still decreasing at the largest degrees computed ($n=96$ at 30°, $n=128$ at 45°). The differences
  shrink roughly geometrically in $\log n$.
- At 30° the fits do not discriminate between a positive limit ($\approx0.029$) and $(\log n)^{-q}$ decay to 0.
- At 45° the limit-0 models fit 3–7× worse than the positive-limit ones, whose limits are $0.037$–$0.069$. This is weak evidence
  that $\delta(45^\circ)>0$, with $\delta(45^\circ)\lesssim0.07$.
- The data do not decide the Question.
- What they do show:
  - the extremal functions are not univalent;
  - they are folded and smooth, with valence small compared with the degree;
  - they beat the best univalent and boundary-singular competitors by a factor of about 2.

## 3. Part (c): special classes

### 3.1 Bounded degree (C1)
**Proposition C1.** For every $n\ge1$ and $\varepsilon\in(0,\pi)$, $\delta_n(\varepsilon)>0$ and the infimum is attained. Moreover
$\delta_n(\varepsilon)\downarrow\delta(\varepsilon)$ as $n\to\infty$. **[proved]**

*Proof.*

Positivity and attainment:
- The set $\{p:\deg p\le n,\ p(0)=0,\ \|p\|_1=1\}$ is compact.
- $p\mapsto\mu_p(\Sigma_\varepsilon)$ is lower semicontinuous on it (Fatou, as in §1.5(1), since $\Sigma_\varepsilon$ is open). So a minimiser
  $p^*$ exists.
- $\mu_{p^*}(\Sigma_\varepsilon)>0$ because $p^*$ is nonconstant with $p^*(0)=0$, and so maps a neighbourhood of $0$ onto a
  neighbourhood of $0$.

Convergence:
- For $f\in L^1_a$ with $f(0)=0$, the dilates $f(rz)$ tend to $f$ in $L^1$, and so do suitable Taylor polynomials of the dilates,
  all vanishing at $0$.
- If $g_k\to f$ in $L^1$ ($f$ nonconstant), pass to an a.e.-convergent subsequence. Then
  $\mathbf 1_{\Sigma_\varepsilon}(g_k)|g_k|\to\mathbf 1_{\Sigma_\varepsilon}(f)|f|$ off the null set $\{\arg f=\pm\varepsilon\}$; at zeros of $f$ both sides
  tend to $0$.
- The domination $|g_k|\to|f|$ in $L^1$ and Pratt's lemma give $\mu_{g_k}(\Sigma_\varepsilon)\to\mu_f(\Sigma_\varepsilon)$, which yields the convergence. $\square$

So "uniformly in degree" is *equivalent* to the Question. The compactness bound is not explicit; numerically $\delta_n$ is as in §2.3.

### 3.2 Double sectors and real coefficients (C2)
**Proposition C2.** For $f\in L^1_a$ with $f(0)=0$ and $\cos\varepsilon<1/C_{00}$:
$\mu_f(\Sigma_\varepsilon\cup-\Sigma_\varepsilon)\ge\frac{1/C_{00}-\cos\varepsilon}{1-\cos\varepsilon}\|f\|_1$. If moreover $f$ has real Taylor
coefficients, then $\mu_f(i\Sigma_\varepsilon)=\mu_f(-i\Sigma_\varepsilon)\ge\frac{1/C_{00}-\cos\varepsilon}{2(1-\cos\varepsilon)}\|f\|_1$. With A2 these are
nontrivial for $\varepsilon>\arccos(1/5.0543)=78.59^\circ$. **[proved]**

*Proof.*
- $|\operatorname{Re}f|\le|f|$ on $f^{-1}(\pm\Sigma_\varepsilon)$ and $|\operatorname{Re}f|\le|f|\cos\varepsilon$ elsewhere. So
  $\|f\|_1/C_{00}\le m+(\|f\|_1-m)\cos\varepsilon$, where $m$ is the double-sector mass.
- For real coefficients, $f(\bar z)=\overline{f(z)}$, so $\nu_f$ is symmetric under $\phi\mapsto-\phi$.
- Apply the first part to $-if$; symmetry splits the mass equally between $\pm i\Sigma_\varepsilon$. $\square$

This uses no balance at all. For the sector around $+1$, real coefficients give nothing beyond A1: the A1 extremal measure
is already symmetric.

### 3.3 Bounded doubling (C3)
**Proposition C3.** For $r\in(0,1)$ and $M\ge1$ there is $\delta(\varepsilon,r,M)>0$ such that $\mu_f(\Sigma_\varepsilon)\ge\delta(\varepsilon,r,M)\|f\|_1$
whenever $f(0)=0$ and $\|f\|_{L^1(\mathbb D)}\le M\|f\|_{L^1(r\mathbb D)}$. **[proved]**

*Proof.*
- Take a normalised sequence violating the claim and a locally uniform limit $f$ (normal family, §1.5(1)).
- Since $\|f_n\|_{L^1(r\mathbb D)}\ge1/M$ and $\overline{r\mathbb D}$ is compact, $\|f\|_{L^1(r\mathbb D)}\ge1/M$, so $f\not\equiv0$.
- Fatou gives $\mu_f(\Sigma_\varepsilon)=0$, contradicting $f(0)=0$. $\square$

This is the $L^1$ analogue of the doubling hypothesis in NS04 Thm 1.5. An *explicit* $\delta(\varepsilon,r,M)$, say polynomial in
$1/\log M$ as in NS04, would be a genuine partial result. We did not obtain one.

### 3.4 Bounded valence (C4) — not resolved **[failed]**
Where univalence enters MS99:
- (i) Koebe distortion on hyperbolic disks of radius $\asymp1/\varepsilon$;
- (ii) the comparison of hyperbolic and quasi-hyperbolic distance in $f(\mathbb D)$;
- (iii) the change of variables $\mu_f(E)=\int_E|w|\,|(f^{-1})'(w)|^2dA(w)$, which feeds Carleman–Tsuji and Beurling's estimate.

For locally univalent $k$-valent $f$:
- (iii) becomes a sum over at most $k$ sheets, i.e. an inequality with a factor $k$.
- (ii) must be replaced by geometry on a $k$-sheeted surface spread over $\mathbb C$.
- (i) needs a distortion theorem on hyperbolic disks with constants depending only on $(k,R)$. This would follow from
  compactness of the normalised family $\{f'(0)=1,\ f'\ne0,\ \text{valence}\le k\}$, i.e. from finite order in Pommerenke's
  linear-invariant sense. We did not verify this.

Without local univalence, (i) fails outright (e.g. $z+tz^2$).

Numerical evidence **[numerical]** (§2.3 table):
- The sampled valence of the polynomial optimisers grows with the degree (45°: 3 at $n=32$, 6 at $n=64$; 30°: 4 at $n=32$, 8 at
  $n=96$), while their ratios decrease.
- They are *not* locally univalent: they have 16–68 critical points in $\mathbb D$, all in $|z|>0.72$.
- So the polynomial data are compatible with "$\delta_k(\varepsilon)>0$ for valence $\le k$, decreasing in $k$".
- Critical points are *not* needed for small ratios, however. §3.5 finds locally univalent maps of valence 3 (2-valent off a
  negligible set) whose ratios match polynomials of degree about 25.

### 3.5 Locally univalent maps of low valence **[numerical]**
`locuni_min.py`, outputs `locuni_eps45.out` and `locuni_eps30.{out,json}`; re-check `locuni_check.py`, output
`locuni_check_eps30.out` and `locuni_check_eps45_deg4.out`. The 45° run was stopped during $\deg h=8$ for time, before writing
its JSON. The deterministic rerun `locuni_min.py 45 4 6` reproduced $\deg h\le4$ exactly and saved `locuni_eps45_deg4.json`, which
is checked as `locuni_eps45.json`.
- **Class.** $f=e^{i\beta}\int_0^ze^{h(t)}dt$, with $h$ a polynomial of degree $m$ and $h(0)=0$. These $f$ are entire, locally univalent
  ($f'=e^{i\beta}e^h\ne0$) and satisfy $f(0)=0$.
- **Method.** As in §2.2, with $\beta$ and the coefficients of $h$ as variables.
  - $f$ and $\partial f/\partial b_k=e^{i\beta}\int_0^zt^ke^h$ come from the Taylor series of $e^h$ to degree 320. A candidate is accepted
    only if the relative size of the last coefficients is below $10^{-10}$.
  - The gradient was checked against finite differences to $1.5\cdot10^{-10}$. The reported value is the sharp ratio on a
    $192\times1024$ grid.
- **Valence.** "Sampled valence" is the maximum, over 200 values $w_0=f(z_0)$ with $z_0$ uniform in $0.999\mathbb D$, of the
  winding number of $f-w_0$ on $|z|=0.999$. That winding number is the exact count of solutions in $0.999\mathbb D$, so this is a
  lower bound for the valence.

| $\deg h$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
|---|---|---|---|---|---|---|---|
| ratio, 45° | .2059 | .1413 | .1238 | .1018 | .1012 | .0989 | .0958 |
| ratio, 30° | .1294 | .0819 | .0671 | .0493 | .0484 | .0452 | — |
| sampled valence (200 samples), both angles | 2 | 2 | 2 | 2 | 2 | 2 | 2 |

For comparison:
- At 45° the explicit families of §2.4 give $\ge0.1466$, and polynomials give $\delta_{24}\le0.0964$ and $\delta_{25}\le0.0954$ (§2.3).
- At 30° the families give $\ge0.0846$, and polynomials give $\delta_{25}\le0.0451$.

**Re-check of the 30°, $\deg h=6$ map** (`locuni_check_eps30.out`):
- The ratio is $0.04517$ on an independent $400\times4096$ grid (vs $0.04511$). The series tail is $5\cdot10^{-51}$, and 41% of the mass
  lies in $|z|>0.9$.
- With 2000 samples the sampled valence is **3**, not 2. Values are taken once on 27.4% of the area, twice on 72.3%, and three
  times on 0.4% (0.1% of the mass).
- So the 200-sample valences can undercount. This map is 3-valent, and 2-valent off a set carrying about 0.1% of the mass.

**Re-check of the 45°, $\deg h=4$ map** (`locuni_check_eps45_deg4.out`):
- The ratio is $0.10180$ on the $400\times4096$ grid (vs $0.10174$), and the tail is $2\cdot10^{-83}$.
- With 2000 samples the sampled valence is 2: values are taken once on 45.6% of the area and twice on 54.4%.
- The $\deg h=5$–$7$ maps at 45° were not re-checked.

Conclusions **[numerical]**:
- **Valence 2–3 is already enough to go far below every univalent map we tested.** With no critical points and sampled valence
  2–3 (2-valent off a negligible set where re-checked), the ratio reaches $0.0958$ at 45° and $0.0452$ at 30°.
  - This is 35% and 47% below the best explicit families of §2.4 ($0.1466$, $0.0846$; the families include all univalent maps
    we tested).
  - It is level with polynomials of degree about 25. For comparison, the degree-32 polynomial optimiser at 45° has sampled
    valence 3 and 16 critical points in $\mathbb D$.
- **Mechanism: not checked.** We expect the same folding of the boundary image as in §2.3, realised on about two sheets. The
  image curves of these maps were not examined.
- **The ratio still decreases with $\deg h$**: by $0.1018\to0.0958$ from $\deg h=4$ to $7$ at 45°, and $0.0493\to0.0452$ from $4$ to
  $6$ at 30°. The data cannot decide whether the infimum over locally univalent maps of valence $\le3$ is positive.
- **For C4.** A bounded-valence theorem must already handle these maps of valence 3 (essentially 2). The univalent value (MS99)
  is not a good proxy for $\delta(\varepsilon,k)$ even for $k=3$.

### 3.6 Real coefficients, sector around the real axis **[numerical]**
C2 covers only the sectors around $\pm i$. For the sectors $\pm\Sigma_\varepsilon$ around the real axis, symmetry $f(\bar z)=\overline{f(z)}$
does not help the linear method: the A1 extremal measure is already symmetric. `real_min.py` (outputs `real_min_eps45.{out,json}`)
minimises over real polynomials, with no rotation allowed. Values are at 45°; "complex" is the §2.3 value at the same degree.

| $n$ | 2 | 4 | 6 | 8 | 12 | 16 | 20 | 24 | 28 | 32 |
|---|---|---|---|---|---|---|---|---|---|---|
| real | .2499 | .1848 | .1531 | .1349 | .1159 | .1068 | .1012 | .0970 | .0939 | .0921 |
| complex | .2186 | .1699 | .1448 | .1299 | .1138 | .1054 | .1002 | .0964 | .0941 | .0919 |
| real / complex | 1.144 | 1.088 | 1.057 | 1.039 | 1.018 | 1.014 | 1.010 | 1.007 | 0.998 | 1.003 |

- At odd degrees $3\le n\le31$, the real and complex minima agree to within $0.5\%$.
- At even degrees the real minima are higher, but the excess falls from 14% ($n=2$) to the optimiser noise level (about
  $\pm0.4\%$) by $n\approx28$. The real minimum over $n\le32$ is $0.0921$, against $0.0917$ for complex coefficients.
- **Conclusion [numerical].** The near-extremal polynomials can be taken real, i.e. symmetric about the axis of the sector. Real
  coefficients give no visible help for the sector around the real axis, so this case looks as hard as the general one. C2 is
  the only real-coefficient gain we found, and it concerns the sectors around $\pm i$ for $\varepsilon>78.59^\circ$.

## 4. Smallest missing lemma
- **For the full Question (narrow sectors).** The smallest concrete statement we cannot prove, and which is *necessary* by B1(b), is
  the half-plane lemma:
  > **(L)** There is $c(\varepsilon)>0$ such that $\mu_F(\Sigma_\varepsilon)\ge c(\varepsilon)\|F\|_{L^1(H)}$ for every $F\in L^1_a(H)$.

  By B1(a,c), $F$ is automatically balanced and cannot omit the sector, so (L) is a quantitative version of B1(c).
  - (L) is also the "one scale" case of the disk problem.
  - Sufficiency would additionally need a gluing lemma across boundary scales, the step done in MS99 §3 by dominant Whitney squares.
  - Either part is beyond the linear-moment method (A6) below about $70^\circ$.
  - **Numerical probe of (L) [numerical].** Write $\zeta=\frac{1+z}{1-z}$ and $f=(F\circ\zeta)\,\zeta'^2$; this is an isometry
    $L^1_a(H)\to L^1_a(\mathbb D)$. Then $\arg F(\zeta(z))=\arg f(z)+4\arg(1-z)$, so
    $\delta_H(\varepsilon)=\inf_f\frac1{\|f\|_1}\int|f|\,\mathbb 1[f(z)(1-z)^4\in\Sigma_\varepsilon]\,dA$ over *all* $f\in L^1_a(\mathbb D)\setminus\{0\}$
    (no condition at $0$). Polynomials are dense, so `halfplane_min.py` (same optimiser as §2.2, twisted basis) gives upper
    bounds $\delta_{H,n}$.
    - At 45° (`halfplane_eps45.out`; the run was stopped at $n=21$ for time) the minima decrease slowly:
      $\delta_{H,n}\le0.2500,\ 0.1959,\ 0.1859,\ 0.1788$ for $n=0,10,16,21$.
    - Disk polynomials of the same degrees reach $0.1202,\ 0.1054,\ 0.0989$ for $n=10,16,21$ (§2.3).
    - So at equal complexity the half-plane model is much harder to push down. This is consistent with (L) holding, with a
      constant well above the disk minima.
    - Caveat: polynomial $f$ give $F=O(|\zeta|^{-4})$, smooth up to $i\mathbb R$, which is essentially a one-scale class. The probe says
      nothing about $F$ with structure at many scales, which is exactly where the gluing problem lives.
- **For part (a).** The explicit range $83.7^\circ$ is limited only by the bound $C_{00}\le5.0543$. The smallest missing lemma is a better
  upper bound for $C_{00}$; $C_{00}\le C$ gives $\varepsilon>\arccos\frac1{2C-1}$. The kernel method with weights $(1-|w|^2)^\alpha$ is
  optimal at $\alpha^*=1.14$. Other kernels, $f=P(2u)$ with any reproducing kernel $K(z,w)$ satisfying
  $\int K(\cdot,w)\bar f=0$, can only lower the constant. Even the exact $C_{00}$ ($\ge2.135$) stops at about $70.7^\circ$ (A6).

## 5. Novelty report (searched 2026-12-09)
**Searched:**
- OpenAlex: all works citing MS99 (W1989156776; 12 listed) and OS88 (W2155908001; 9 listed). Titles, authors and abstracts
  were checked.
- Full texts read: MS99; NS04; X. Huang, *On conditions for Teichmüller mappings of the unit disk*, RIMS Kôkyûroku 882 (1994)
  125–131.
- Excerpts: OS88 p. 1 ("one can learn that $C(B)<7$ from [Ax] (see Theorem 1.21)"); Huang–Taniguchi, Kyoto J. Math. 35 (1995)
  ("Ortel and Smith gave a simple proof that $C(B)<204$ … the better estimate due to S. Axler").
- arXiv API (math.CV: extremal dilatation; sector + Bergman; argument + Bergman + univalent; "angular distribution of mass")
  and general web search.

**Not accessible to us:** OS88 full text (HTTP 403), Hu93 itself, Shen (JMAA 2000), the Handbook surveys of Reich (2002) and
Krushkal (2005), and Axler's 1988 survey.

**What the citing literature contains.**
- Ramos Fernández and coauthors (2004–2024) extend MS99 to weighted Bergman, Bergman–Orlicz, Besov and Bloch-type spaces,
  always for univalent maps or special classes.
- Karafyllia–Karamanlis (J. Anal. Math. 2023) treat conformal maps.
- NS04 restate the non-univalent case as open.
- The OS88 citers are quasiconformal papers that use the OS/Huang angle ranges, with no new range (Huang 1994/1995;
  Huang–Taniguchi 1995).
- None treats non-univalent $f$, gives explicit sector ranges, or bounds $C_0$ below 7.

**Huang's theorem checked at the source.**
- Huang 1994, Theorem 3 (quoting Hu93): $\|\kappa\|_\infty=k<1$, $\frac\pi2<\theta<\frac\pi2+\arcsin\frac1{2C(B)-1}$, and
  $\kappa\in S^k[-\theta,\theta]\cup S^{k'}(\theta,2\pi-\theta)\cup\{0\}$ for some $k'<k$. Then $\kappa$ is extremal iff it is of
  Teichmüller form.
- $C(B)$ is exactly $C_0$. The case $k'=0$ is the hypothesis used in A3.
- The statement is verified; its proof was not seen.

| claim | verdict |
|---|---|
| A1 | The *range* is KNOWN in substance: Hu93 + MS99 duality give the same formula with $C_0$. The direct angular-mass proof, the explicit $\delta(\varepsilon)$, and the replacement of $C_0$ by $C_{00}$ are NEW AS FAR AS WE CAN TELL. |
| A2, A4 | The technique (weighted Bergman kernels, $L^1$ kernel norms via ${}_2F_1$) is KNOWN. The constants $C_{00}\le5.0543$ and $C_0\le5.6114$ are NEW AS FAR AS WE CAN TELL; previously known: $C_0<204$ (OS88), $C_0<7$ (Axler). |
| A2' | NEW AS FAR AS WE CAN TELL. The best range derivable from the literature (Hu93 + $C_0<7$ + duality) is $\varepsilon>90^\circ-\arcsin\frac1{13}=85.59^\circ$; OS88 + $C_0<7$ give $85.91^\circ$. A2' gives $83.70^\circ$ unconditionally, with explicit $\delta$. |
| A3 | KNOWN in substance (MS99 sketch); written out rigorously here. |
| A5 | $C_{00}\ge\pi/2$ is trivial. Huang–Taniguchi record only "$C(B)\ge1$". $C_{00}>\pi/2$ and the numerical $2.135$ are NEW AS FAR AS WE CAN TELL (minor). |
| A6 | NEW AS FAR AS WE CAN TELL |
| B1 | NEW AS FAR AS WE CAN TELL (elementary) |
| numerics B2, B3, C4, C5 (§2.3–2.4, §3.5–3.6, §4) | no prior numerics found |
| C1, C3 | routine compactness (MS99 p. 96 normal-family remark); KNOWN in spirit |
| C2 | NEW AS FAR AS WE CAN TELL (elementary) |
| C4 | open; no literature found on $k$-valent or locally univalent versions |

## 6. Files
- `code_A/quad.py` (grids).
- `code_A/kernel_bounds.py` and `.out` (A2, A4, §1.3 table).
- `code_A/c00_lower.py` and `.out` (A5).
- `code_A/linear_cap.py` and `.out` (A6).
- `code_A/sector_min.py` and `code_A/sector_min_hi.py`, with outputs `sector_min_eps{30,45,60,90}.{out,json}` and
  `sector_min_eps30_hi`, `sector_min_eps45_hi`, `sector_min_eps45_hi2` (`.out`, `.json`; the JSON files hold the optimal
  coefficients) (B2, §2.3).
- `code_A/extrap.py` and `extrap.out` (fits in §2.3).
- `code_A/analyse_opt.py` with `analyse_opt.out` ($n=32$) and `analyse_opt_hi.out` (larger degrees); `code_A/plot_opt.py` and
  `code_A/sector_min_eps45.png` (structure of the optimisers).
- `code_A/families.py` and `.out` (§2.4).
- `code_A/locuni_min.py` with `locuni_eps45.out` and `locuni_eps30.{out,json}`; `code_A/locuni_check.py` with
  `locuni_check_eps30.out`, `locuni_check_eps45_deg4.out` and `locuni_eps45_deg4.json` (§3.5, locally univalent maps).
- `code_A/real_min.py` and `real_min_eps45.{out,json}` (§3.6, real coefficients).
- `code_A/halfplane_min.py` and `halfplane_eps45.{out,json}` (§4, numerical probe of (L); stopped at $n=21$).

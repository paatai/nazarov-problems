# Blind reconstruction A — one-sided-distribution-uncertainty (N130), level 1

Author: Curated by Paata Ivanisvili.

- Date: 2026-12-10.
- Role: blind reconstructor, level 1 (statements only, no proofs).
- Read: `targets/ROLES.md`; `targets/one-sided-distribution-uncertainty/blind_statements_A.md`; `NOTE.md` §1–§3 (lines 1–160,
  stopping before §4); `catalog/papers/P004.md`; `catalog/papers/P005.md`; `data/pdf/P004.txt`; the published literature listed in §0.3.
- Not read: `constructor_A.md`, `code_A/`, `audit_hostile_A.md`, `code_hostile_A/`, `AUDIT.md` (not opened at all), `NOTE.md` §4–§6.
  Disclosure: after all proofs and computations below were finished, a text search in `NOTE.md` for the wording of form (c) also
  displayed five isolated lines from its later sections (one list item and four rows of a status table that name statements and
  their status; no arguments). Nothing below depends on them.
- Independence: every proof below was reconstructed from the statements in `blind_statements_A.md` and the cited literature. No
  written proof of R1–R6 was seen, so this report makes no comparison with the constructor's proofs.
- No git writes of any kind were made. The only files written are this report and the folder `code_blind_A/`. Per the task
  instructions nothing was appended to `AUDIT.md`.
- STATUS: complete.

## Summary

| | Verdict | Constant / correction / extra hypothesis | § |
|---|---|---|---|
| R1 | **proved** (pointwise and $L^1$-tail forms; roles exchanged too) | reaches $b_2(p)$ **exactly**, no factor lost; no extra hypothesis | 2 |
| R2 | **proved**: (i), even **at** the threshold; (ii); (iii) | (i): for every $B,B'>0$ with $B^{1/p}B'^{1/p'}\le b_2(p)$ there is $f\not\equiv0$ with pointwise bounds on both sides; (ii): the Gaussian shows $C=2\pi$ is not admissible; (iii): $b=(Ba^p/B')^{1/p'}$ | 3 |
| R3 | **proved**: (i) and both directions of (ii) | none | 4 |
| R4 | **proved** (reduces to R1 in $L^1$-tail form with constant $BK^{-p}-\delta$) | none | 5 |
| R5 | **proved under the extra hypothesis (S)**: $f_1,f_2$ vanish a.e. on $(0,\infty)$ and $f_2\in L^2$. **Not reconstructed** as literally written: then $f_1=-f\chi_{(0,\infty)}$, $f_2=f$ is always admissible, and R5 is *equivalent* to the open form (b) with $K(p)=K^2b_2(p)$ | (S) | 6 |
| R6 | **false as literally written**: no $c$ depending on $L\lvert J\rvert$ alone exists (take $q\equiv1$, $\lvert J\rvert\to0$). **Proved** with $c=\frac1L\cot\frac{\pi}{2L\lvert J\rvert}=\lvert J\rvert\,c_0(L\lvert J\rvert)$, $c_0(\kappa)=\frac1\kappa\cot\frac{\pi}{2\kappa}$; the "in particular" clause then holds as stated, with $\sqrt{c/\lvert J\rvert}=\sqrt{c_0(L\lvert J\rvert)}$ | normalization of $c$ | 7 |

**In the verdict vocabulary of `ROLES.md`** (level 1; comparison with the written proofs is left to whoever holds both
documents):
- R1, R2, R3, R4: the independent reconstruction succeeded (VALID, agreement with the written proof not assessed);
- R5: INCONCLUSIVE as literally stated, VALID under (S);
- R6: INVALID as literally stated, with a scaling counterexample; VALID with the corrected constant.

**Constant in R1.** The proof in §2 reaches $b_2(p)$ exactly; no step loses a factor. The threshold is sharp in the strongest
sense: by §3.1, for every pair with $B^{1/p}B'^{1/p'}\le b_2(p)$, *equality included*, there is a nonzero $f$ satisfying
R1(i)–(ii) even pointwise. So neither the constant nor the strict inequality can be improved.

**How the rearrangement invariance is handled (R1).** Write $q=p'$. The proof never uses a pointwise bound on $\hat f$; only an
average of $\log|\hat f|$ over $\mathbb R_-$ enters. $\hat f$ continues analytically into the lower half-plane. On the sector
$\{\pi<\arg\zeta<\pi+\pi/q\}$ adjacent to $\mathbb R_-$, it grows at most like $e^{(A+o(1))|\operatorname{Im}\zeta|^q}$, with
$A=\frac{(2\pi)^q}{q(pB)^{q/p}}$. The map $\zeta=-z^{1/q}$ sends the upper half-plane onto this sector, and we use the
Poisson–Jensen inequality for $\log|\hat f(-z^{1/q})|$ on the half-disc $\{|z|<R,\operatorname{Im}z>0\}$ at $z=iy_0$. Pulled back
to $s=|\xi|$ on $\mathbb R_-$, the harmonic-measure density is $W_R(s)=qs^{q-1}P_R(s^q)$. Because $q>1$, this density is,
up to a harmless $O(R^{-2})$ term, **non-increasing** in $s$ beyond a fixed point $s_1$. Against a non-increasing weight, a rearrangement inequality (Lemma R) shows
that the distributional hypothesis gives the same leading term as a pointwise one:
$\int\log^-|\hat f|\,W_R\ge\frac{y_0B'}\pi\log R-O(1)$. This is compared with the growth term $\frac{y_0}{\pi}A\sin^q(\pi/q)\log R$
from the other side of the sector, and $B'>A\sin^q(\pi/q)$ is exactly $B^{1/p}B'^{1/q}>b_2(p)$.

Exceptional sets of $\hat f$ spread far out on $\mathbb R_-$ cannot produce a counterexample. Putting the large values of
$|\hat f|$ far out forces the small ones toward the origin, where the weight is largest, and that only *increases*
$\int\log^-|\hat f|\,W_R$ (§2.6). Numerical experiments agree (§8).

## 0. Conventions and outside results

### 0.1 Conventions

- $\hat f(\xi)=\int f(x)e^{-2\pi ix\xi}dx$, extended to $L^2$ by Plancherel, $\|\hat f\|_2=\|f\|_2$.
- $1<p<\infty$ and, in §1–§6, $q:=p'=p/(p-1)$ (in §7 the letter $q$ is the trigonometric sum of R6).
- $\mathbb C_\pm=\{\pm\operatorname{Im}z>0\}$, $\log^\pm=\max(\pm\log,0)$, $\chi_E$ = indicator.
- $b_2(p)=\frac{2\pi\sin(\pi/q)}{p^{1/p}q^{1/q}}$; it is symmetric under $p\leftrightarrow q$ because $\sin(\pi/q)=\sin(\pi/p)$.
- $g^*$ is the decreasing rearrangement of $|g|$. "$\Psi$ majorizes $|g|$ in distribution on $\mathbb R_-$" means
  $|\{\xi<0:|g(\xi)|>\Psi(t)\}|\le t$ for $t\ge t_0$, equivalently $(g\chi_{\mathbb R_-})^*(t)\le\Psi(t)$ for $t\ge t_0$.
- Optimal exceptional sets. For $b>0$ there is $\Sigma\subset\mathbb R_-$ with $|\Sigma|\le b$ and
  $\int_{\mathbb R_-\setminus\Sigma}|\hat f|^2=\beta(b)$. Indeed, put $g=\hat f\chi_{\mathbb R_-}$ and $y=g^*(b)$. If $y>0$, then
  $|\{|g|\ge y\}|\ge b$, so we may take $\Sigma=\{|g|>y\}\cup\Sigma'$ with $\Sigma'\subset\{|g|=y\}$ of measure $b-|\{|g|>y\}|$.
  If $y=0$, take $\Sigma=\{|g|>0\}$. In both cases equimeasurability gives $\int_{\mathbb R_-\setminus\Sigma}|g|^2=\int_b^\infty(g^*)^2$.
  The same holds for $\alpha$.

### 0.2 Elementary facts

- **(E1) Legendre.** For $a\ge0$, $A>0$, $1<r<\infty$: $\sup_{\sigma\ge0}(a\sigma-A\sigma^r)=\frac{a^{r'}}{r'(rA)^{r'/r}}$, attained at
  $\sigma=(a/(rA))^{1/(r-1)}$.
- **(E2) Threshold identity.** With $A_0:=\frac{(2\pi)^q}{q(pB)^{q/p}}$:
  $B'>A_0\sin^q\frac\pi q\iff B'^{1/q}>\frac{2\pi\sin(\pi/q)}{q^{1/q}(pB)^{1/p}}\iff B^{1/p}B'^{1/q}>b_2(p)$.
- **(E3) Symmetry.** For $f\in L^2$ put $\tilde f:=\overline{\hat f}$. Fourier inversion gives $\hat{\tilde f}=\bar f$, so
  $|\tilde f|=|\hat f|$ and $|\hat{\tilde f}|=|f|$. Hence every hypothesis on the pair $(f,\hat f)$ becomes the same hypothesis on
  $(\hat{\tilde f},\tilde f)$, and $\tilde f\equiv0\iff f\equiv0$.

### 0.3 Outside results (exact statements; hypotheses are checked where they are used)

- **[G1]** J. B. Garnett, *Bounded Analytic Functions*, revised 1st ed., Graduate Texts in Mathematics 236, Springer, 2007,
  Ch. II §4. Inequality (4.3): for $F\in H^p(\mathbb C_+)$, $0<p\le\infty$,
  $\log|F(z_0)|\le\int\log|F(t)|\,P_{z_0}(t)\,dt$, where $P_{z_0}(t)=\frac{y_0}{\pi((t-x_0)^2+y_0^2)}$ and $F(t)$ denotes the
  non-tangential boundary values. It is derived there from Theorem 4.1 by a change of variables. Consequence used: if
  $F\not\equiv0$, pick $z_0$ with $F(z_0)\ne0$; since $P_{z_0}(t)\asymp(1+t^2)^{-1}$, we get $\int\frac{\log|F(t)|}{1+t^2}dt>-\infty$.
  Corollary 4.2: if $F\in H^p$ and $F(t)=0$ on a set of positive measure, then $F\equiv0$.
- **[G2]** Garnett, ibid., Ch. II, Theorem 4.4. Let $h$ be a nonzero nonnegative function in $L^p(\mathbb R)$. Then there is
  $F\in H^p(\mathbb C_+)$ with $|F(t)|=h(t)$ a.e. if and only if $\int\frac{\log h(t)}{1+t^2}dt>-\infty$.
- **[G3]** Paley–Wiener, as in Garnett, ibid., Ch. II, Exercise 2(a)(iv) (same Fourier convention as here): for $1\le p\le2$,
  $g\in L^p(\mathbb R)$ is the non-tangential limit of an $H^p(\mathbb C_+)$ function iff $\hat g(s)=0$ for a.e. $s<0$. For $p=2$ see
  also W. Rudin, *Real and Complex Analysis*, 3rd ed., McGraw–Hill, 1987, Theorem 19.2.
- **[Ra]** T. Ransford, *Potential Theory in the Complex Plane*, London Math. Soc. Student Texts 28, Cambridge Univ. Press, 1995,
  Theorem 2.3.1(b) (maximum principle). If $u$ is subharmonic on a domain $D$ and $\limsup_{z\to\zeta}u(z)\le0$ for all
  $\zeta\in\partial D$, then $u\le0$ on $D$. It is used only for a bounded $D$, where the boundary in the sphere is the boundary in
  $\mathbb C$.
- **[Ru]** Rudin, ibid., Theorem 13.6 (Runge). Let $K\subset\mathbb C$ be compact and let $\{\alpha_j\}$ contain one point in each
  component of $S^2\setminus K$. If $\Omega\supset K$ is open, $f\in H(\Omega)$ and $\varepsilon>0$, there is a rational function $R$
  with poles only in $\{\alpha_j\}$ and $|f-R|<\varepsilon$ on $K$. When $S^2\setminus K$ is connected we may take $\{\alpha_j\}=\{\infty\}$,
  so $R$ is a polynomial. Used only in a sharpness remark in §7.
- **[In]** A. E. Ingham, "Some trigonometrical inequalities with applications to the theory of series", Math. Z. 41 (1936),
  367–379. The weighted argument of §7 is his; it is reproduced in full, so nothing from the paper is used as a black box.
- Context only (not used): G. W. Morgan, "A note on Fourier transforms", J. London Math. Soc. 9 (1934), 187–192.

Also used: $\log|g|$ is subharmonic for holomorphic $g$. It is u.s.c., harmonic off the zeros of $g$, and equal to $-\infty$ at
the zeros, where the sub-mean-value inequality is trivial.

## 1. Two lemmas

### Lemma A (Poisson–Jensen inequality on a half-disc)

Let $R>0$, $D_R:=\{|z|<R,\ \operatorname{Im}z>0\}$ and $0<y_0<R$. For $t\in(-R,R)$ and $\psi\in(0,\pi)$ put
$$P_R(t)=\frac{y_0}{\pi}\Big(\frac1{t^2+y_0^2}-\frac{R^2}{R^4+t^2y_0^2}\Big),\qquad
Q_R(\psi)=\frac{R^2-y_0^2}{2\pi}\Big(\frac1{|Re^{i\psi}-iy_0|^2}-\frac1{|Re^{i\psi}+iy_0|^2}\Big).$$
If $v:\overline{D_R}\to[-\infty,\infty)$ is u.s.c., bounded above, and subharmonic in $D_R$, then
$$v(iy_0)\le\int_{-R}^Rv(t)P_R(t)\,dt+\int_0^\pi v(Re^{i\psi})\,Q_R(\psi)\,d\psi. \tag{A.1}$$
Moreover:
- $P_R$ is even, and $0\le P_R(t)\le\frac{y_0}{\pi(t^2+y_0^2)}$;
- $P_R(t)\ge\frac{y_0}{\pi}\big(\frac1{t^2+y_0^2}-\frac1{R^2}\big)$;
- $0\le Q_R(\psi)\le\frac{32y_0}{\pi R}\sin\psi$ for $R\ge2y_0$.

*Proof.* Let $\Lambda(z)=((R+z)/(R-z))^2$. It maps $D_R$ conformally onto $\mathbb C_+$ and extends to a homeomorphism of
$\overline{D_R}$ onto $\overline{\mathbb C_+}\cup\{\infty\}$: the diameter goes to $(0,\infty)$, the arc to $(-\infty,0)$
(since $\Lambda(Re^{i\psi})=-\cot^2(\psi/2)$), and $R\mapsto\infty$.

Let $\phi$ be continuous on $\partial D_R$. Then $\Phi=\phi\circ\Lambda^{-1}$ is continuous on $\mathbb R\cup\{\infty\}$, and its
Poisson integral is harmonic in $\mathbb C_+$ and continuous up to the boundary with boundary values $\Phi$. Hence
$H_\phi=\mathcal P[\Phi]\circ\Lambda$ is harmonic in $D_R$, continuous on $\overline{D_R}$, and equal to $\phi$ on $\partial D_R$.
Changing variables, $H_\phi(iy_0)=\int\phi\,d\omega$, where $\omega$ is the pull-back of
$\frac{\operatorname{Im}\Lambda(iy_0)}{\pi|x-\Lambda(iy_0)|^2}dx$. This pull-back density equals $P_R(t)\,dt$ on the diameter and
$Q_R(\psi)\,d\psi$ on the arc. That is an identity between explicit functions; it was verified exactly by computer algebra
(`code_blind_A/r1_kernel_symbolic.py`, both differences simplify to $0$) and numerically (§8).

Now take continuous $\phi_n\downarrow v$ on $\partial D_R$, for example
$\phi_n(\zeta)=\sup_{\zeta'\in\partial D_R}\big(\max(v(\zeta'),-n)-n|\zeta-\zeta'|\big)$. Then $v-H_{\phi_n}$ is subharmonic in
$D_R$. At every $\zeta\in\partial D_R$, $\limsup_{z\to\zeta}(v-H_{\phi_n})(z)\le v(\zeta)-\phi_n(\zeta)\le0$, by upper
semicontinuity of $v$ on $\overline{D_R}$. By [Ra], $v(iy_0)\le\int\phi_n\,d\omega$. Monotone convergence ($\phi_n\le\phi_1$, which
is bounded) gives (A.1).

The bounds:
- $P_R\ge0$ is equivalent to $(R^2-t^2)(R^2-y_0^2)\ge0$;
- the upper bound for $P_R$ drops the subtracted term, and the lower bound uses $\frac{R^2}{R^4+t^2y_0^2}\le R^{-2}$;
- for $w=Re^{i\psi}$, $\frac1{|w-iy_0|^2}-\frac1{|w+iy_0|^2}=\frac{4Ry_0\sin\psi}{|w-iy_0|^2|w+iy_0|^2}$ and $|w\pm iy_0|\ge R/2$.

$\square$

### Lemma R (rearrangement against a non-increasing weight)

Assume:
- $0\le a<b\le\infty$ and $w:[a,b)\to[0,\infty)$ is non-increasing;
- $\lambda:[0,\infty)\to[0,\infty)$ is non-decreasing and $t_0\ge0$;
- $u:\mathbb R_-\to[0,\infty]$ is measurable with
$$|\{\xi<0:\ u(\xi)<\lambda(t)\}|\le t\qquad(t\ge t_0).$$

Then
$$\int_{-b}^{-a}u(\xi)\,w(|\xi|)\,d\xi\ \ge\ \int_{t_0}^{b-a}\lambda(t)\,w(a+t)\,dt\qquad(\text{the right side is }0\text{ if }b-a\le t_0).$$

*Proof.* Put $v(s)=u(-s)$.

Step (1): for $0<\ell\le b-a$, $\int_a^{a+\ell}v\ge\int_{t_0}^{\ell}\lambda$. Let $\tau(y):=\inf\{t\ge t_0:\lambda(t)>y\}$. If
$t\ge t_0$ and $\lambda(t)>y$, then $\{v\le y\}\subset\{v<\lambda(t)\}$ has measure $\le t$, so
$|\{s\in[a,a+\ell]:v(s)>y\}|\ge\ell-t$. Taking the infimum over such $t$ gives $|\{v>y\}\cap[a,a+\ell]|\ge(\ell-\tau(y))^+$. By the
layer-cake formula and Tonelli,
$$\int_a^{a+\ell}v\ \ge\int_0^\infty(\ell-\tau(y))^+dy=\int_{t_0}^{\ell}|\{y\ge0:\tau(y)<t\}|\,dt=\int_{t_0}^{\ell}\lambda(t^-)\,dt=\int_{t_0}^{\ell}\lambda(t)\,dt.$$
Here $\tau(y)<t$ iff $y<\sup_{[t_0,t)}\lambda=\lambda(t^-)$, and $\lambda(t^-)=\lambda(t)$ except at countably many $t$.

Step (2): since $w$ is non-increasing, $I_y:=\{s\in[a,b):w(s)>y\}$ is an initial segment of $[a,b)$, of length $\ell(y)$. By
Tonelli and step (1),
$$\int_{-b}^{-a}u(\xi)w(|\xi|)d\xi=\int_0^\infty\!\!\int_{I_y}v\,ds\,dy\ \ge\int_0^\infty\!\!\int_{t_0}^{\ell(y)}\lambda(t)\,dt\,dy=\int_{t_0}^{b-a}\lambda(t)\,|\{y:\ell(y)>t\}|\,dt.$$
Finally, $|\{y:\ell(y)>t\}|=w(a+t)$ for all but countably many $t$. $\square$

Lemma R is sharp. For strictly increasing $\lambda$, equality holds when $u=+\infty$ on $(-a,0)$ and on $(-\infty,-b)$,
$u=0$ on $(-a-t_0,-a)$, and $u(-a-t)=\lambda(t)$ for $t\in(t_0,b-a)$; the case $t_0=0$ is checked in §8.
Its content is that, against a non-increasing weight, the least favourable arrangement compatible with the distributional
constraint is the monotone one: $u$ small near $-a$ and increasing outward.

## 2. R1 — proved, with the exact constant $b_2(p)$

**Theorem (R1).** Let $f\in L^2(\mathbb R)$ and $B,B'>0$. Assume
- (i′) $\int_{-\infty}^{-r}|f|\le Ce^{-Br^p}$ for all $r\ge0$;
- (ii) $|\{\xi<0:|\hat f(\xi)|>C_0e^{-B't^q}\}|\le t$ for all $t\ge t_0$.

If $B^{1/p}B'^{1/q}>b_2(p)$, then $f\equiv0$. The same holds with the roles of $f$ and $\hat f$ exchanged.

### 2.1 Reductions

*Pointwise decay implies $L^1$-tail decay with the same $B$.* Suppose $|f(x)|\le Ce^{-B|x|^p}$ for a.e. $x<0$.
- For $r\ge1$: $\int_{-\infty}^{-r}|f|\le C\int_r^\infty\frac{s^{p-1}}{r^{p-1}}e^{-Bs^p}ds\le\frac{C}{pB}e^{-Br^p}$.
- For $0\le r<1$: $\int_{-\infty}^{-r}|f|\le C\Gamma(1+\frac1p)B^{-1/p}\le C\Gamma(1+\frac1p)B^{-1/p}e^{B}e^{-Br^p}$.

*Roles exchanged.* Suppose $\hat f$ has pointwise or $L^1$-tail decay $e^{-B'|\xi|^{q}}$ on $\mathbb R_-$, and $C_0e^{-Bt^p}$
majorizes $|f|$ in distribution on $\mathbb R_-$. Then $\tilde f=\overline{\hat f}$ (E3) satisfies (i′)–(ii) with $(p,B,B')$
replaced by $(q,B',B)$, because $q'=p$. The threshold becomes $B'^{1/q}B^{1/p}>b_2(q)=b_2(p)$, the same condition. So the theorem
for the exponent $q$ gives $\tilde f\equiv0$, hence $f\equiv0$.

Without loss of generality $C_0\ge1$, and $t_0\ge1$ is large enough that $B't_0^q\ge\log C_0$. Fix $\delta\in(0,B)$ and put
$A_\delta:=\frac{(2\pi)^q}{q(p(B-\delta))^{q/p}}$; then $A_\delta\downarrow A_0$ as $\delta\downarrow0$.

### 2.2 Step 1: analytic continuation and growth

Let $\hat f_-(\zeta)=\int_{-\infty}^0f(x)e^{-2\pi ix\zeta}dx$ and $\hat f_+(\zeta)=\int_0^\infty f(x)e^{-2\pi ix\zeta}dx$, and write
$\eta:=-\operatorname{Im}\zeta$.

**Lemma 1.**
- (a) $\hat f_-$ is entire, and for $\eta\ge0$, $|\hat f_-(\zeta)|\le K_\delta(1+\eta)e^{A_\delta\eta^q}$, with
  $K_\delta=C\max(1,2\pi\Gamma(1+\frac1p)\delta^{-1/p})$.
- (b) $\hat f_+$ is holomorphic in $\mathbb C_-$, and $|\hat f_+(\zeta)|\le\|f\|_2(4\pi\eta)^{-1/2}$.
- (c) $F:=\hat f_-+\hat f_+$ is holomorphic in $\mathbb C_-$, and $F(\cdot-i\varepsilon)\to\hat f$ in $L^2_{\rm loc}(\mathbb R)$ as
  $\varepsilon\downarrow0$.

*Proof.* (a) Let $m(\sigma)=\int_{-\infty}^{-\sigma}|f|\le Ce^{-B\sigma^p}$. By Tonelli,
$\int_{-\infty}^0|f(x)|e^{a|x|}dx=m(0)+\int_0^\infty ae^{a\sigma}m(\sigma)\,d\sigma$. By (E1) with $r=p$ and $A=B-\delta$,
$a\sigma-B\sigma^p\le\frac{a^q}{q(p(B-\delta))^{q/p}}-\delta\sigma^p$, and $\int_0^\infty e^{-\delta\sigma^p}d\sigma=\Gamma(1+\frac1p)\delta^{-1/p}$.
Take $a=2\pi\eta$ and use $|e^{-2\pi ix\zeta}|=e^{2\pi|x|\eta}$ for $x<0$. The integral converges locally uniformly on
$\mathbb C$, so $\hat f_-$ is entire.

(b) Cauchy–Schwarz, using $|e^{-2\pi ix\zeta}|=e^{-2\pi x\eta}$ for $x>0$.

(c) $\hat f_-(\cdot-i\varepsilon)\to\hat f_-$ locally uniformly on $\mathbb R$. Also $\hat f_+(\cdot-i\varepsilon)$ is the Fourier
transform of $f\chi_{(0,\infty)}e^{-2\pi\varepsilon x}$, which tends to $f\chi_{(0,\infty)}$ in $L^2$; so by Plancherel
$\hat f_+(\cdot-i\varepsilon)\to\widehat{f\chi_{(0,\infty)}}$ in $L^2(\mathbb R)$. Finally
$\hat f=\hat f_-|_{\mathbb R}+\widehat{f\chi_{(0,\infty)}}$ a.e. $\square$

Hence, with $\ell(\eta):=\log2+\log^+(K_\delta(1+\eta))+\frac12\log^+\frac{\|f\|_2^2}{4\pi\eta}$, for every $\zeta\in\mathbb C_-$
$$\log|F(\zeta)|\le A_\delta\eta^q+\ell(\eta).\tag{2.1}$$

### 2.3 Step 2: Poisson–Jensen inequality in the sector

Let $\Theta(z):=-z^{1/q}$ on $\overline{\mathbb C_+}$ (principal branch, $\arg z\in[0,\pi]$). It maps $\mathbb C_+$ conformally onto
the sector $\{\pi<\arg\zeta<\pi+\pi/q\}\subset\mathbb C_-$ and is continuous on $\overline{\mathbb C_+}$. Its boundary values:
- $t>0$ goes to $-t^{1/q}\in\mathbb R_-$;
- $-t$ ($t>0$) goes to $t^{1/q}e^{i(\pi+\pi/q)}$, with $|\operatorname{Im}\Theta(-t)|^q=t\sin^q(\pi/q)$;
- on the arc, $|\operatorname{Im}\Theta(Re^{i\psi})|=R^{1/q}\sin(\psi/q)\le R^{1/q}$.

If $F\equiv0$ on $\mathbb C_-$, Lemma 1(c) gives $\hat f=0$, so $f\equiv0$. Otherwise fix $y_0>0$ and $R\ge\max(2y_0,1)$. For
$0<\varepsilon\le1$, $G_\varepsilon(z):=F(\Theta(z)-i\varepsilon)$ is holomorphic in $D_R$ and continuous on $\overline{D_R}$, so
Lemma A applies to $v=\log|G_\varepsilon|$. Let $\varepsilon\downarrow0$ along a sequence.
- The left side tends to $\log|G(iy_0)|$, where $G:=F\circ\Theta$.
- On $(0,R)$, substitute $t=s^q$. The integral becomes $\int_0^{R^{1/q}}\log|F(-s-i\varepsilon)|\,W_R(s)\,ds$ with
  $W_R(s):=qs^{q-1}P_R(s^q)\le\frac{qy_0}\pi\frac{s^{q-1}}{s^{2q}+y_0^2}$, which is bounded uniformly in $R$ and $s$. By Lemma 1(c),
  along a subsequence $F(-s-i\varepsilon)\to\hat f(-s)$ in $L^2(0,R^{1/q})$ and a.e. The $\log^+$ parts converge because
  $|\log^+a-\log^+b|\le|a-b|$, and Fatou's lemma applies to the $\log^-$ parts. So the $\limsup$ is at most
  $\int_0^{R^{1/q}}\log|\hat f(-s)|W_R(s)\,ds$.
- On $(-R,0)$ and on the arc, $\log|G_\varepsilon|\to\log|G|$ pointwise. By (2.1) there is an $\varepsilon$-independent
  majorant: use $\eta\le|\operatorname{Im}\Theta|+1$ in the increasing part of the bound and $\eta\ge|\operatorname{Im}\Theta|$ in
  the decreasing $H^2$ part. It is integrable against $\omega$ (the logarithmic singularity at $\eta\to0$ is integrable). The
  reverse Fatou lemma gives $\limsup\le\int\log|G|\,d\omega$.

Since $P_R$ is even, for every $R\ge\max(2y_0,1)$:
$$\log|G(iy_0)|\le\underbrace{\int_0^{R^{1/q}}\log|\hat f(-s)|\,W_R(s)\,ds}_{I_-}+\underbrace{\int_0^R\log|G(-t)|\,P_R(t)\,dt}_{I_{\rm ray}}
+\underbrace{\int_0^\pi\log|G(Re^{i\psi})|\,Q_R(\psi)\,d\psi}_{I_{\rm arc}}.\tag{PJ}$$

### 2.4 Step 3: the three terms

*Ray.* By (2.1) with $\eta=t^{1/q}\sin(\pi/q)$, $\log|G(-t)|\le A_\delta\sin^q(\frac\pi q)\,t+\ell(t^{1/q}\sin\frac\pi q)$, and the
right side is $\ge0$. So by Lemma A
$$I_{\rm ray}\le\int_0^R\Big(A_\delta\sin^q(\tfrac\pi q)\,t+\ell(\cdot)\Big)\frac{y_0\,dt}{\pi(t^2+y_0^2)}
\le\frac{y_0A_\delta\sin^q(\pi/q)}{2\pi}\log\Big(1+\frac{R^2}{y_0^2}\Big)+c_1\le\frac{y_0A_\delta\sin^q(\pi/q)}{\pi}\log R+c_2 .$$
Here $c_1=\int_0^\infty\ell(t^{1/q}\sin\frac\pi q)\frac{y_0dt}{\pi(t^2+y_0^2)}<\infty$, because $\ell$ grows logarithmically and has
an integrable logarithmic singularity at $0$.

*Arc.* By (2.1) with $\eta=R^{1/q}\sin(\psi/q)\le R^{1/q}$, and $Q_R\le\frac{32y_0}{\pi R}\sin\psi$,
$$I_{\rm arc}\le\frac{32y_0}{\pi R}\int_0^\pi\Big(A_\delta R+\log2+\log^+(K_\delta(1+R^{1/q}))+\tfrac12\log^+\tfrac{\|f\|_2^2}{4\pi R^{1/q}\sin(\psi/q)}\Big)\sin\psi\,d\psi
\le\frac{64y_0A_\delta}{\pi}+O\Big(\frac{\log R}{R}\Big).$$
On $[0,\pi]$, $\sin(\psi/q)$ vanishes only at $\psi=0$ (because $\pi/q<\pi$), and only to first order.

*The term on $\mathbb R_-$.* Split $\log=\log^+-\log^-$.
- Since $\log^+a\le a^2/2$, $\int\log^+|\hat f(-s)|\,W_R\le\frac12\sup W_R\,\|f\|_2^2=:c_3$, independent of $R$.
- For the $\log^-$ part put $s_1:=\big(\frac{q-1}{q+1}\big)^{1/(2q)}y_0^{1/q}$ and
$$V_R(s):=\frac{qy_0}{\pi}\,s^{q-1}\Big(\frac1{s^{2q}+y_0^2}-\frac1{R^2}\Big).$$
  By Lemma A, $W_R\ge V_R$, and $W_R\ge0$. On $[s_1,\infty)$, $V_R$ is non-increasing: first,
  $\frac{d}{ds}\frac{s^{q-1}}{s^{2q}+y_0^2}=\frac{s^{q-2}((q-1)y_0^2-(q+1)s^{2q})}{(s^{2q}+y_0^2)^2}\le0$ for $s\ge s_1$; second,
  $-s^{q-1}/R^2$ is non-increasing because $q>1$. So $V_R^+$ is non-increasing on $[s_1,R^{1/q})$ and $0\le V_R^+\le W_R$ there.
  **This monotonicity is where $q>1$ is used, and it is what makes the rearrangement harmless.**

Apply Lemma R with $u=\log^-|\hat f|$ on $\mathbb R_-$, $\lambda(t)=(B't^q-\log C_0)^+$, $a=s_1$, $b=R^{1/q}$ and $w=V_R^+$. The
hypothesis holds: if $\lambda(t)>0$, then $\{u<\lambda(t)\}=\{|\hat f|>C_0e^{-B't^q}\}$, which has measure $\le t$ for $t\ge t_0$ by
(ii). Restrict the integral to $[s_1,R^{1/q})$, bound $W_R\ge V_R^+$ there, apply Lemma R, and use $V_R^+\ge V_R$. Writing
$\sigma=s_1+t$, this gives
$$\int_0^{R^{1/q}}\!\log^-|\hat f(-s)|\,W_R\ \ge\int_{t_0}^{R^{1/q}-s_1}\!\lambda(t)V_R(s_1+t)\,dt\ \ge\ \frac{qy_0}{\pi}\Big[B'J_1-(\log C_0)J_2-B'J_3\Big].$$
In the second inequality, $\lambda(t)=B't^q-\log C_0$ for $t\ge t_0$, and the dropped term $\frac{qy_0}{\pi}(\log C_0)\sigma^{q-1}R^{-2}$
is $\ge0$. The three integrals are
- $J_1=\int_{t_0}^{R^{1/q}-s_1}\frac{t^q\sigma^{q-1}}{\sigma^{2q}+y_0^2}dt$;
- $J_2=\int_0^\infty\frac{\sigma^{q-1}}{\sigma^{2q}+y_0^2}dt<\infty$;
- $J_3=R^{-2}\int_0^{R^{1/q}}t^q\sigma^{q-1}dt\le2^{q-1}$ (for $R^{1/q}\ge s_1$).

From $(s_1+t)^{q+1}-t^{q+1}\le(q+1)s_1(s_1+t)^q$,
$$\frac{t^q\sigma^{q-1}}{\sigma^{2q}+y_0^2}\ge\frac1t-\frac{(q+1)s_1}{t(s_1+t)}-\frac{y_0^2}{t(s_1+t)^{2q}},$$
so $J_1\ge\log\frac{R^{1/q}-s_1}{t_0}-c_4\ge\frac1q\log R-c_5$ once $R^{1/q}\ge2s_1$. Therefore
$$I_-\le c_3-\frac{y_0B'}{\pi}\log R+c_6 .$$

### 2.5 Step 4: conclusion and the constant

Adding the three bounds in (PJ), for all large $R$,
$$\log|G(iy_0)|\le\frac{y_0}{\pi}\Big(A_\delta\sin^q\frac\pi q-B'\Big)\log R+c_7(y_0,\delta,f).$$
By (E2), $B^{1/p}B'^{1/q}>b_2(p)$ means $B'>A_0\sin^q(\pi/q)$, so we can choose $\delta>0$ with $B'>A_\delta\sin^q(\pi/q)$. Letting
$R\to\infty$ gives $G(iy_0)=0$. This holds for every $y_0>0$, so $F$ vanishes on the curve $\Theta(i(0,\infty))\subset\mathbb C_-$.
Hence $F\equiv0$ and $f\equiv0$. $\blacksquare$

**Constant check.** The places where a constant could be lost are:
- the ray bound: $\frac12\log(1+R^2/y_0^2)=\log R+O(1)$, exact to leading order;
- the arc bound: $O(1)$;
- Lemma R: a shift by $s_1$ and an $R^{-2}$ correction, both $O(1)$;
- the choice of $\delta$, which is arbitrary.

The two leading coefficients $\frac{y_0}\pi A_0\sin^q\frac\pi q$ and $\frac{y_0}{\pi}B'$ are exact, so the threshold is exactly
$b_2(p)$.

For the Gaussian $f=e^{-\pi x^2}$ ($p=q=2$, $B=B'=\pi$, $A_0\sin^2\frac\pi2=\pi$) the two coefficients coincide. In that case
$G(z)=e^{-\pi z}$, $\log|G|$ is harmonic, (PJ) is an equality, and $I_-=-I_{\rm ray}=-y_0\log R+O(1)$. This was checked numerically
to $10^{-14}$ (§8).

### 2.6 Remarks

1. *Pointwise Phragmén–Lindelöf is not needed.* The proof never uses the size of $\hat f$ at individual points of $\mathbb R_-$.
   Only $\int\log|\hat f(-s)|W_R(s)\,ds$ enters, and only its leading $\log R$ term matters. Up to $O(1)$, that term is the same
   for every arrangement of $|\hat f|$ on $\mathbb R_-$ allowed by (ii).
2. *Exceptional sets spread far out.* Among the arrangements allowed by (ii), $\int\log^-|\hat f|\,W_R$ is smallest when the set
   where $|\hat f|$ is large sits next to $-s_1$, where $W_R$ is largest. Moving that set outward pushes the small values of
   $|\hat f|$, i.e. the large values of $\log^-|\hat f|$, toward the origin, which can only increase the integral. This is
   Lemma R: the extremal arrangement is the monotone one. So no counterexample of this type exists.

   The experiments in §8, item 5, agree. With finitely many far-out bumps, short windows suggest a smaller exponent, but on
   long windows the distributional exponent is still $B'=\pi$; only $C_0$ grows. With infinitely many bumps at $-2^k$ of height
   $e^{-\pi4^k}$, the pointwise exponent of $|\hat f|$ is $\pi/2$ and the distributional one is $\approx2.18$. Both are below
   threshold: $\sqrt{\pi\cdot2.18}\approx2.61<\pi$.
3. *What is used off $\mathbb R_-$.* Of $f$ on $\mathbb R_+$, only $f\chi_{(0,\infty)}\in L^2$; of $\hat f$ on $\mathbb R_+$,
   nothing beyond $L^2$.

## 3. R2

### 3.1 R2(i): examples below and at the threshold (proved)

**Proposition.** Let $p\ge2$ (so $q\in(1,2]$) and $\mu>0$. On $\overline{\mathbb C_-}$ define
$$E(\zeta)=\exp\big(i\mu e^{i\pi/q}(-\zeta)^q\big),\qquad F_1(\zeta)=\frac{E(\zeta)}{\zeta-i},$$
with $(-\zeta)^q=|\zeta|^qe^{iq\arg(-\zeta)}$ and $\arg(-\zeta)\in[0,\pi]$. Let $f_1=\mathcal F^{-1}[F_1|_{\mathbb R}]$, and put
$B'=\mu\sin\frac\pi q$, $H_*=\sin^{1-q}\frac\pi q$, $B_*=\frac{(2\pi)^p}{p(q\mu H_*)^{p/q}}$. Then $f_1\in L^2$, $f_1\not\equiv0$,
$$|\hat f_1(\xi)|\le e^{-B'|\xi|^q}\ (\xi<0),\qquad|f_1(x)|\le C_1e^{-B_*|x|^p}\ (x<0),\qquad B_*^{1/p}B'^{1/q}=b_2(p).$$

*Proof.* For $-\zeta=re^{i\theta}$ with $\theta\in[0,\pi]$: $\log|E|=-\mu r^q\sin(q\theta+\pi/q)$.

(a) At $\theta=0$ ($\zeta=\xi<0$): $|E(\xi)|=e^{-\mu\sin(\pi/q)|\xi|^q}$, and $|\xi-i|\ge1$.

(b) At $\theta=\pi$ ($\xi>0$): $q\pi+\pi/q\in(2\pi,\frac52\pi]$ for $q\in(1,2]$, so $|E(\xi)|=e^{-c\xi^q}$ with $c>0$. Hence
$F_1\in L^1\cap L^2$, $f_1$ is given by an absolutely convergent integral, and $f_1\not\equiv0$.

(c) *Angular lemma.* For $\theta\in(0,\pi)$ let $H(\theta)=-\sin(q\theta+\pi/q)/\sin^q\theta$. Then
$$H'(\theta)=\frac{q\sin((q-1)\theta+\pi/q)}{\sin^{q+1}\theta}.$$
Since $(q-1)\theta+\pi/q\in(0,(q-1)\pi+\pi/q)\subset(0,2\pi)$ (because $q-1+1/q<2$), $H'>0$ for $\theta<\pi/q$ and $H'<0$ for
$\theta>\pi/q$. So $\max H=H(\pi/q)=\sin^{1-q}(\pi/q)=H_*$.

(d) *Integrals along horizontal lines.* On the line $\operatorname{Im}\zeta=-\eta$, $\eta>0$, we have $\theta\in(0,\pi)$ and
$r=\eta/\sin\theta$, so $\log|E|=\mu\eta^qH(\theta)\le\mu H_*\eta^q$. By (a) and (b) there is $\delta_1>0$ with
$-\sin(q\theta+\pi/q)\le-c_0<0$ for $\theta\in[0,\delta_1]\cup[\pi-\delta_1,\pi]$. Points with $\theta\in[\delta_1,\pi-\delta_1]$ have
$|\xi|\le\eta\cot\delta_1$; at all other points $|E|\le e^{-\mu c_0|\xi|^q}$. Using $|\xi-i\eta-i|\ge1+\eta$,
$$\int|F_1(\xi-i\eta)|\,d\xi\le\frac{2\eta\cot\delta_1}{1+\eta}e^{\mu H_*\eta^q}+\int e^{-\mu c_0|\xi|^q}d\xi\le C_1e^{\mu H_*\eta^q}.$$

(e) *Contour shift.* $F_1$ is holomorphic in $\mathbb C_-$ and continuous on $\overline{\mathbb C_-}$. On the vertical sides of the
rectangles $[-X,X]\times[-\eta,0]$, $|F_1|\le e^{-\mu c_0X^q}$ for large $X$, so those sides contribute nothing in the limit. By
Cauchy's theorem, for $x<0$, $f_1(x)=\int F_1(\xi-i\eta)e^{2\pi ix(\xi-i\eta)}d\xi$, so $|f_1(x)|\le C_1e^{\mu H_*\eta^q-2\pi|x|\eta}$.
Minimizing over $\eta$ with (E1) ($r=q$, $A=\mu H_*$, $a=2\pi|x|$) gives $|f_1(x)|\le C_1e^{-B_*|x|^p}$.

(f) $B_*^{1/p}B'^{1/q}=\frac{2\pi}{p^{1/p}q^{1/q}}\big(\sin(\pi/q)/\sin^{1-q}(\pi/q)\big)^{1/q}=\frac{2\pi\sin(\pi/q)}{p^{1/p}q^{1/q}}=b_2(p)$. $\square$

**Covering all pairs.**
- $p\ge2$: let $B,B'>0$ with $B^{1/p}B'^{1/q}\le b_2(p)$, and take $\mu=B'/\sin(\pi/q)$. Then $B_*=(b_2(p)/B'^{1/q})^p\ge B$, so
  $f_1$ satisfies R1(i) pointwise with $B$, and R1(ii) pointwise (hence in distribution) with $B'$.
- $1<p<2$: apply the proposition with $p'>2$ in place of $p$ (its dual exponent is then $p$), with $\mu$ chosen so that the
  proposition's Fourier-side constant equals $B$. This gives $h$ with $|\hat h(\xi)|\le e^{-B|\xi|^p}$ and
  $|h(x)|\le C_1e^{-\tilde B_*|x|^{p'}}$ on $\mathbb R_-$, where $\tilde B_*=(b_2(p)/B^{1/p})^{p'}\ge B'$. Then $f=\overline{\hat h}$
  works by (E3).
- $p=2$: the Gaussian $e^{-\pi x^2}$ ($B=B'=\pi$) realizes the threshold, as do its dilates $e^{-\pi x^2/\lambda^2}$
  ($B=\pi/\lambda^2$, $B'=\pi\lambda^2$). For $q=2$, $E$ is the Gaussian $e^{-\mu\zeta^2}$.

So R2(i) holds, and it remains true with "$<$" replaced by "$\le$". Hence the strict inequality in R1 is necessary.

Without the factor $(\zeta-i)^{-1}$, $\mathcal F^{-1}E$ has the exact rate $B_*$. Saddle-point heuristics, confirmed numerically
in §8 but not used, give the prefactor $|x|^{(p-1)(2-q)/2}$; dividing by $\zeta-i$ multiplies it by $|x|^{-(p-1)}$.

### 3.2 R2(ii): every admissible $C$ satisfies $C>2\pi$ (proved)

If (a) holds with $C$, it holds with every $C'>C$, since $e^{C'ab}\ge e^{Cab}$. So it suffices to show that $C=2\pi$ is not
admissible. For $f=e^{-\pi x^2}$: $\hat f=f$ and $(f\chi_{\mathbb R_-})^*(t)=e^{-\pi t^2}$, so
$\alpha(a)=\beta(a)=\int_a^\infty e^{-2\pi t^2}dt\le\frac{e^{-2\pi a^2}}{4\pi a}$. Along $a=b\to\infty$,
$e^{2\pi a\cdot a}(\alpha(a)+\beta(a))\le\frac1{2\pi a}\to0$. So the joint $\liminf$ is $0$ while $f\not\equiv0$.

### 3.3 R2(iii) (proved)

*(a) with constant $C$ implies (b) with $K(p)=C/2$.* Let $C_0e^{-Bt^p}$ and $C_0e^{-B't^q}$ majorize $|f|$, $|\hat f|$ in
distribution on $\mathbb R_-$, with $B^{1/p}B'^{1/q}>C/2$. For $a\ge t_0$,
$\alpha(a)\le C_0^2\int_a^\infty e^{-2Bt^p}dt\le\frac{C_0^2}{2pBa^{p-1}}e^{-2Ba^p}$, and the same bound holds for $\beta(b)$ with
$(B',q)$. Take $b=(Ba^p/B')^{1/q}$. Then $B'b^q=Ba^p$ and $ab=(B/B')^{1/q}a^{1+p/q}=(B/B')^{1/q}a^p$, so
$$e^{Cab}(\alpha(a)+\beta(b))\le c\,\exp\big(a^p[C(B/B')^{1/q}-2B]\big)\to0 .$$
The exponent is negative because $C(B/B')^{1/q}<2B\iff C<2B^{1/p}B'^{1/q}$. By (a), $f\equiv0$.

*(b) implies (c).* Let the majorants be $\Phi\le Ce^{-\varepsilon t^p}$ and $\Psi\le Ce^{-\varepsilon t^r}$, with
$\frac1p+\frac1r<1$, i.e. $r>q$. For every $M>0$, $\varepsilon t^r\ge Mt^q-c_M$ on $[0,\infty)$, so $Ce^{c_M}e^{-Mt^q}$ also
majorizes $|\hat f|$ in distribution. Choose $M$ with $\varepsilon^{1/p}M^{1/q}>K(p)$; then (b) gives $f\equiv0$.

## 4. R3

### 4.1 R3(i) (proved)

*Case $f=0$ a.e. on $(-\infty,-R)$, $f\not\equiv0$.* Then $f_R:=f(\cdot-R)$ vanishes on $(-\infty,0)$, and
$\hat f_R(\xi)=e^{-2\pi iR\xi}\hat f(\xi)$. The function $g(\xi):=\hat f_R(-\xi)$ has $\hat g(s)=f_R(s)=0$ for $s<0$. By [G3], $g$ is
the boundary function of some $\mathcal G\in H^2(\mathbb C_+)$, $\mathcal G\not\equiv0$. By [G1],
$\int\frac{\log|\hat f(\xi)|}{1+\xi^2}d\xi=\int\frac{\log|g|}{1+\xi^2}>-\infty$. Since $\log^+|\hat f|\le|\hat f|^2$, it follows that
$$\Lambda:=\int_{\mathbb R}\frac{\log^-|\hat f(\xi)|}{1+\xi^2}\,d\xi<\infty .$$

Suppose $\liminf_{a,b\to\infty}e^{Cab}(\alpha(a)+\beta(b))=0$ for some $C>0$. Then there are $a_k,b_k\to\infty$ with
$\beta(b_k)\le e^{-Ca_kb_k}$.
- If $\beta(b_k)=0$, then $\hat f=0$ on a subset of $\mathbb R_-$ of infinite measure, contradicting [G1, Cor. 4.2].
- Otherwise take $\Sigma_k\subset\mathbb R_-$ with $|\Sigma_k|\le b_k$ and $\int_{\mathbb R_-\setminus\Sigma_k}|\hat f|^2=\beta(b_k)$
  (§0.1), and let $S_k=(-3b_k,0)\setminus\Sigma_k$, so $|S_k|\ge2b_k$. Jensen's inequality for the concave $\log$ on the probability
  space $(S_k,d\xi/|S_k|)$ gives, once $\beta(b_k)\le2b_k$,
$$\int_{S_k}\log^-|\hat f|\ \ge\ -\tfrac12\int_{S_k}\log|\hat f|^2\ \ge\ \tfrac{|S_k|}2\log\frac{|S_k|}{\beta(b_k)}\ \ge\ b_k\log\frac{2b_k}{\beta(b_k)} .$$
  Hence, for $b_k\ge1$, $\Lambda\ge\frac{b_k\log(2b_k/\beta(b_k))}{1+9b_k^2}\ge\frac{Ca_kb_k^2}{1+9b_k^2}\ge\frac{Ca_k}{10}\to\infty$, a
  contradiction.

*Case $\hat f=0$ a.e. on $(-\infty,-R)$.* Apply the first case to $\tilde f=\overline{\hat f}$ (E3). This swaps $\alpha$ and $\beta$,
and the joint $\liminf$ over $a,b\to\infty$ is symmetric in $a,b$.

### 4.2 R3(ii) (proved)

($\Rightarrow$) Let $f\not\equiv0$ vanish on $\mathbb R_-$ and satisfy $|\{\xi<0:|\hat f|>e^{-\psi(t)}\}|\le t$ for $t\ge t_0$. As in
§4.1 (with $R=0$), $\int\frac{\log^-|\hat f|}{1+\xi^2}<\infty$. Apply Lemma R with $u=\log^-|\hat f|$, $\lambda=\psi$,
$w(s)=\frac1{1+s^2}$, $a=0$ and $b=N\to\infty$. The hypothesis holds because, when $\psi(t)>0$,
$\{u<\psi(t)\}=\{|\hat f|>e^{-\psi(t)}\}$. This gives
$\int_{t_0}^\infty\frac{\psi(t)}{1+t^2}dt\le\int_{\mathbb R_-}\frac{\log^-|\hat f|}{1+\xi^2}<\infty$, and $\psi$ is bounded on $[0,t_0]$.

($\Leftarrow$) Let $h(\xi)=\frac{e^{-\psi(|\xi|)}}{1+|\xi|}$. Then $0<h\le\frac{e^{-\psi(0)}}{1+|\xi|}\in L^2$, and
$\int\frac{\log h}{1+\xi^2}=-\int\frac{\psi(|\xi|)+\log(1+|\xi|)}{1+\xi^2}>-\infty$. By [G2] ($p=2$) there is
$\mathcal G\in H^2(\mathbb C_+)$ with $|\mathcal G|=h$ a.e. on $\mathbb R$, and by [G3] $\widehat{\mathcal G|_{\mathbb R}}=0$ on
$(-\infty,0)$. Put $f:=\widehat{\mathcal G|_{\mathbb R}}$. Then $f\in L^2$, $f=0$ on $\mathbb R_-$, $f\not\equiv0$, and
$\hat f(\xi)=\mathcal G(-\xi)$, so $|\hat f(\xi)|=h(\xi)\le e^{-\psi(|\xi|)}$. Consequently
$\{\xi<0:|\hat f|>e^{-\psi(t)}\}\subset\{\xi<0:\psi(|\xi|)<\psi(t)\}\subset(-t,0)$, which has measure $\le t$ for every $t\ge0$.

## 5. R4 (proved, as a corollary of R1)

Let $Y=\max_i|y_i|$ and $d(x)=\min_i|x-y_i|$, so $d(x)\ge|x|-Y$. For each rational $t\ge t_0$, the inclusion holds outside a null
set $Z_t$; let $Z=\bigcup_tZ_t$, again null. Take $x<0$, $x\notin Z$, with $d(x)>Kt_0$. Every rational $t\in[t_0,d(x)/K)$ has
$x\notin\bigcup_i[y_i-Kt,y_i+Kt]$, hence $|f(x)|\le\Phi(t)$. Letting $t\uparrow d(x)/K$ through rationals, and using that $\Phi$ is
continuous and decreasing,
$$|f(x)|\le\Phi(d(x)/K)\le C_0e^{-BK^{-p}(|x|-Y)^p}.$$
For $r\ge r_0:=Y+Kt_0$, using $(s-Y)^p\ge s^p-pYs^{p-1}$ for $s\ge Y$ and $s^{p-1}=o(s^p)$,
$$\int_{-\infty}^{-r}|f|\le C_0\int_r^\infty e^{-BK^{-p}(s-Y)^p}ds\le C_0\int_r^\infty e^{-BK^{-p}s^p+pBK^{-p}Ys^{p-1}}ds\le C_\delta e^{-(BK^{-p}-\delta)r^p}.$$
For $0\le r<r_0$, $\int_{-\infty}^{-r}|f|\le\sqrt{r_0}\|f\|_2+\int_{-\infty}^{-r_0}|f|<\infty$. So $f$ satisfies (i′) with constant
$BK^{-p}-\delta$, and (ii) with $B'$. Since $(BK^{-p}-\delta)^{1/p}B'^{1/q}\to K^{-1}B^{1/p}B'^{1/q}>b_2(p)$ as $\delta\to0$, R1 gives
$f\equiv0$.

With the roles exchanged, apply the same argument to $\tilde f$ with exponent $q$ ((E3) and $b_2(q)=b_2(p)$). Only the
displayed inclusion is used: neither $y_i\le0$ nor the separate hypothesis that $\Phi$ majorizes $|f|$ in distribution is needed.

## 6. R5

**Literal reading: not reconstructed (equivalent to the open problem).** Nothing in R5 restricts where $f_1,f_2$ live. Then, for
every $f$ in the setting of (b), the pair $f_1:=-f\chi_{(0,\infty)}$, $f_2:=f$ is admissible:
- $f_1+f_2=f\chi_{\mathbb R_-}$ a.e.;
- $f_1=0$ on $\mathbb R_-$, so R1(i) holds for $f_1$ with any constant;
- $\hat f-\hat f_2=0$.

So R5 implies (b) with $K(p)=K^2b_2(p)$, in particular with $K(p)=b_2(p)$ when $K=1$. Conversely, (b) with $K(p)=K^2b_2(p)$
implies R5 trivially, because R5's hypotheses contain those of (b) with that threshold. As written, R5 is therefore *equivalent*
to the form (b), which is open (`NOTE.md`, header and §2–§3), and the decomposition hypothesis is vacuous. It is neither proved
nor refuted here.

**Reading (S): proved.** Under (S), $f_1$ and $f_2$ vanish a.e. on $(0,\infty)$ and $f_2\in L^2$; this is the natural reading of
"$f\chi_{\mathbb R_-}=f_1+f_2$" as a splitting of the restriction of $f$ to $\mathbb R_-$.
- Let $g:=f-f_2=f\chi_{(0,\infty)}+f_1\in L^2$. On $\mathbb R_-$, $g=f_1$, so $g$ satisfies (i′) with $BK^{-p}$.
- $\hat g=\hat f-\hat f_2$ is majorized in distribution on $\mathbb R_-$ by $C_1e^{-B'K^{-q}t^q}$.
- Since $(BK^{-p})^{1/p}(B'K^{-q})^{1/q}=K^{-2}B^{1/p}B'^{1/q}>b_2(p)$, R1 gives $g\equiv0$, hence $f=0$ a.e. on $(0,\infty)$.
- Then $\hat{\hat f}(s)=f(-s)=0$ for $s<0$, so by [G3] $\hat f$ is the boundary function of an $H^2(\mathbb C_+)$ function. If
  $f\not\equiv0$, [G1] gives $\int\frac{\log^-|\hat f|}{1+\xi^2}<\infty$.
- But in the setting of (b), $C_0e^{-B't^q}$ majorizes $|\hat f|$ in distribution on $\mathbb R_-$. Lemma R with
  $w=\frac1{1+s^2}$ gives $\int_{\mathbb R_-}\frac{\log^-|\hat f|}{1+\xi^2}\ge\int_{t_0}^\infty\frac{(B't^q-\log C_0)^+}{1+t^2}dt=\infty$,
  since $q>1$. So $f\equiv0$.

Under (S), the majorant $\Phi$ of $|f|$ is not used. The condition $f_2\in L^2$ only serves to put $g$ in $L^2$; the proof of R1
uses just $g\chi_{(0,\infty)}\in L^2$ and (i′).

## 7. R6

Here $q(\xi)=1+\sum_{j=1}^nc_je^{-2\pi is_j\xi}$ with $s_1\ge L$ and $s_{j+1}-s_j\ge L$. Put $s_0=0$ and $c_0=1$; then all the
frequencies $s_0<s_1<\dots<s_n$ have gaps $\ge L$.

**The literal statement is false.** Suppose some $c=c(\kappa)>0$ worked for all $L,J$ with $L|J|=\kappa>1$. Take $q\equiv1$ (or
$c_1$ arbitrarily small), let $|J|\to0$ and set $L=\kappa/|J|$. Then $\int_J|q|^2=|J|\to0$, a contradiction. The parameter
$\rho\in(0,1)$ plays no role.

**Corrected statement (proved).** If $L|J|>1$, then
$$\int_J|q|^2\ \ge\ \frac1L\cot\frac{\pi}{2L|J|}\sum_{j=0}^n|c_j|^2\ \ge\ \frac1L\cot\frac{\pi}{2L|J|}=|J|\,c_0(L|J|),\qquad c_0(\kappa)=\frac1\kappa\cot\frac{\pi}{2\kappa}>0 .$$
Hence $|q|\le\rho$ on $J$ is impossible for $\rho<\sqrt{c/|J|}=\sqrt{c_0(L|J|)}$, so the "in particular" clause holds as stated
with $c=|J|\,c_0(L|J|)$.

*Proof (Ingham's weight).* Translating $J$ to $[-T,T]$, where $2T=|J|$, multiplies each $c_j$ by a unimodular factor. Put
$\lambda_j=-2\pi s_j$; then $|\lambda_j-\lambda_l|\ge\gamma|j-l|$ with $\gamma=2\pi L$. Let $k(t)=\cos\frac{\pi t}{2T}$ on $[-T,T]$
and $0$ elsewhere, so $0\le k\le\chi_J$, and
$$\hat k_I(x):=\int k(t)e^{ixt}dt=\frac{4\pi T\cos(Tx)}{\pi^2-4T^2x^2},\qquad\hat k_I(0)=\frac{4T}\pi .$$
Using $|c_jc_l|\le\frac12(|c_j|^2+|c_l|^2)$,
$$\int_J|q|^2\ge\int|q|^2k=\sum_{j,l}c_j\bar c_l\,\hat k_I(\lambda_j-\lambda_l)\ge\sum_j|c_j|^2\Big(\frac{4T}\pi-\sum_{l\ne j}|\hat k_I(\lambda_j-\lambda_l)|\Big).$$
Since $2T\gamma=2\pi L|J|>\pi$, for $|x|\ge\gamma$ we have $|\hat k_I(x)|\le\frac{4\pi T}{4T^2x^2-\pi^2}$, which is decreasing in $|x|$.
Put $c:=\frac{\pi}{2T\gamma}=\frac1{2L|J|}<\frac12$ and use $\sum_{m\ge1}\frac1{m^2-c^2}=\frac1{2c^2}-\frac{\pi\cot\pi c}{2c}$:
$$\sum_{l\ne j}|\hat k_I(\lambda_j-\lambda_l)|\le2\sum_{m\ge1}\frac{4\pi T}{4T^2\gamma^2m^2-\pi^2}=\frac{2\pi}{T\gamma^2}\Big(\frac1{2c^2}-\frac{\pi\cot\pi c}{2c}\Big)=\frac{4T}{\pi}-\frac{2\pi}{\gamma}\cot(\pi c).$$
Therefore $\int_J|q|^2\ge\frac{2\pi}{\gamma}\cot(\pi c)\sum_j|c_j|^2=\frac1L\cot\frac{\pi}{2L|J|}\sum_j|c_j|^2$. $\square$

*Sharpness of $L|J|>1$.* Let $L|J|<1$ and take $s_j=jL$. Then $q(\xi)=P(e^{-2\pi iL\xi})$ with $P$ a polynomial and $P(0)=1$, and
$e^{-2\pi iL\xi}$ runs over a closed arc $\Gamma$ of the unit circle of length $2\pi L|J|<2\pi$. Let $K=\Gamma\cup\{0\}$; then
$S^2\setminus K$ is connected. Apply [Ru] to the function equal to $1$ near $0$ and $0$ near $\Gamma$. This gives polynomials with
$|P(0)-1|<\varepsilon$ and $|P|<\varepsilon$ on $\Gamma$. After normalizing so that $P(0)=1$, $\sup_\Gamma|P|\le\frac\varepsilon{1-\varepsilon}$.
So no lower bound survives, even for $\sup_J|q|$. The critical case $L|J|=1$ is not addressed here.

## 8. Code and numerical evidence

This section is evidence only; the proofs above do not depend on it. All scripts are in `code_blind_A/`, each runs in seconds, and
each output is saved next to it as `*.out`.

1. `r1_kernel_symbolic.py`: the kernels $P_R,Q_R$ of Lemma A equal the pulled-back half-plane Poisson kernel exactly (both
   symbolic differences simplify to $0$).
2. `r1_harmonic_measure.py`:
   - $P_R,Q_R$ reproduce $1$, $\operatorname{Re}z^2$, $\operatorname{Im}z^3$ and $\operatorname{Re}e^{z/R}$ at random interior
     points (max error $2.5\cdot10^{-11}$), and match the pull-back to $9\cdot10^{-13}$;
   - $W_R$ is non-increasing on $[s_1,R^{1/q}]$ and $W_R\ge V_R$ for all $q\in\{1.05,1.25,1.5,2,3,6\}$, $y_0\in\{0.3,1,4\}$ and
     $R\in\{10,10^3,10^6\}$ tested with $R^2>\frac{q+1}{q-1}y_0^2$ (the proof itself only uses the monotonicity of $V_R^+$);
   - the Lemma R lower bound $L(R)=\int\lambda(t)V_R^+(s_1+t)\,dt$ satisfies $L(R)-\frac{y_0B'}{\pi}\log R\to$ const ($-1.147$,
     $-1.403$, $-1.972$, $-3.28$ for $q=1.25,1.5,2,3$);
   - the ray bound minus $\frac{y_0A\sin^q(\pi/q)}{\pi}\log R$ tends to $0$.
3. `lemma_r_and_spread.py`, part (1): Lemma R holds in 300 random discretized cases (the minimum of LHS − RHS is $3.5>0$). The
   tightness case gives LHS = RHS = $6.061755$.
4. `lemma_r_and_spread.py`, part (2), the full inequality (PJ) for $p=2$:
   - Gaussian at the threshold: equality to $10^{-14}$. The $\mathbb R_-$ piece equals minus the ray piece, and both are
     $\mp y_0\log R+O(1)$ with an $O(1)$ term that is stable in $R$;
   - $\hat f=e^{-\pi\xi^2}+e^{-\pi(\xi+5)^2}$ (a far bump on $\mathbb R_-$, zeros of $F$ inside the sector): the inequality holds
     with positive gaps (for example $1.53\to1.99$ for $y_0=0.5$, $R=50\to3200$).
5. `lemma_r_and_spread.py`, part (3), spread-out exceptional sets for $p=2$, $B=\pi$:
   - one bump at $-40$: window fits give $B'=0.785$ on $t\in(6,12)$ but $B'=\pi$ on $(100,200)$ and $(300,450)$, so nothing is
     gained asymptotically;
   - bumps at $-2^k$ of height $e^{-\pi4^k}$: the pointwise exponent is $\pi/2$ and the distributional exponent is
     $B'_{\rm eff}\approx2.1765$ (stable over windows), so $\sqrt{BB'_{\rm eff}}\approx2.615<\pi$.

   No violation of R1 was found.
6. `r2_extremal.py`:
   - $\arg\max H=\pi/q$ for $q\le2.617$; beyond $(3+\sqrt5)/2$ the maximum jumps to $\theta\to\pi$, and only $q\le2$ is used;
   - the formula for $H'$ holds to $8\cdot10^{-10}$;
   - $-\log|f(x)|/|x|^p$ approaches $B_*$ ($B_*=471.53$, $31.82$, $\pi^2$, $6.628$ for $q=1.25,1.5,2,2.5$; for example $9.806$ at
     $x=-3$ for $q=2$), with $B_*^{1/p}B'^{1/q}=b_2(p)$ to all printed digits. The saddle-point prefactor matches (ratio $1.00000$
     for $q=2$);
   - for the threshold example $F_1=E/(\zeta-i)$, $\log|f_1(x)|+B_*|x|^p$ stays bounded above (and decreases) for $q=1.25,1.5,2$.
7. `r6_ingham.py`:
   - the exact minimum of $\int_J|q|^2$ (Gram matrix, 50 digits) is at least $1.6$ times the bound $\frac1L\cot\frac{\pi}{2L|J|}$ in
     all random tests with $L|J|\in\{1.05,1.2,1.5,2,4\}$;
   - lattice frequencies give exactly $|J|$ for integer $L|J|$;
   - for $L|J|<1$ the minimum tends to $0$ ($4.2\cdot10^{-2}\to4.2\cdot10^{-8}$ for $n=4\to24$ at $L|J|=0.5$);
   - the script also prints the scaling counterexample to the literal R6.

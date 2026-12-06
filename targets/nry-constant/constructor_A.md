# Constructor A — target `nry-constant` (P139-Q2): the sharp constant in NRY's inequality (**)

First pass, 2026-12-06. I did not read `constructor_B.md`.
Mechanism: (i) a *lifting lemma* that turns every finite-width body into an element of the wide-limit problem
with the same value; (ii) a moment-space reduction (Markov–Krein upper principal representation) of the wide-limit
problem to an explicit 3-parameter rational function; (iii) a certified (ball-arithmetic) maximization of that
function. The code is in `targets/nry-constant/code/`, and every number below has a script and an `.out` log there.

Tags: **[proved]** = complete proof written here (still pending audit and blind reconstruction, as ROLES.md
requires); **[proved, computer-assisted]** = complete proof in which one finite-dimensional inequality is
verified by rigorous ball arithmetic, with two independent certificates; **[numerical]** = evidence only.

---------------------------------------------------------------------------------------------------------------------

## 0. Results

**Theorem A** [proved, computer-assisted (Lemma F only)]. Let $\mathcal Q$ be the class of sets that (**) concerns (§1).
Then for every $Q\in\mathcal Q$
$$c_p(Q)-c_a(Q)\;<\;\kappa,\qquad \sup_{Q\in\mathcal Q}\big(c_p-c_a\big)=\kappa ,$$
$$\kappa = 0.09028\,65829\,58070\,28088\,90140\,91047\,95734\,87991\,16978\,99624\,31448\ldots,$$
where $\kappa$ is the unique positive root of
$$360k^6+1992k^5+3876k^4-1890k^3+129k^2+34k-3 .$$
This polynomial is irreducible over $\mathbb Q$ with Galois group $S_6$ (sympy `galois_group`, logged in
`exact_algebra.out`; not used in any proof), so $\kappa$ has no expression in radicals.
The supremum is **not attained**. It is approached in the wide limit $\ell\to\infty$ with support lines of
slope $s^*\ell$, by the pentagons of §6.3. [numerical: every near-maximizer found by search has $\ell^{-1}\approx0$.]
The same supremum holds for the paper's own class, i.e. polygons $\Omega$ without vertical sides (Lemma 0).

Consequences:
- (**) holds with $\kappa$ in place of $\tfrac16$, and $\kappa$ is best possible.
- NRY's suspected value $\tfrac1{12}$ is false. The excess is $\kappa-\tfrac1{12}=0.00695\ldots$.
- The unsheared wide-limit value $(2-\sqrt3)/3=0.089316\ldots$ (horizontal strip, trapezoid) is also not the answer.
  Shearing the strip gains $9.7\cdot10^{-4}$.

**K1** [proved]. The hexagon $Q_1$ with vertices
$$(-1,10),\ (-\tfrac{99}{100},0),\ (-\tfrac15,0),\ (0,20),\ (0,120),\ (-\tfrac{99}{100},21)$$
equals $\Omega_0$ for the heptagon $\Omega=Q_1\cup\mathrm{conv}\{(0,20),(0,120),(1,170)\}$. This $\Omega$ has no
vertical sides, its projection is $[-1,1]$, and its longest vertical chord is $E_0=\{0\}\times[20,120]$, with
parallel support lines $y=20+100x$ and $y=120+100x$. Its values are
$$c_a=-\tfrac{79301}{203700},\qquad c_p=-0.30055574796725979723918098\ldots,\qquad
c_p-c_a=0.08874714844903868091496727\ldots\;>\;\tfrac1{12}+0.0054 .$$
The arb enclosures in `k1_example.out` have radii below $10^{-41}$.
§2 also gives a purely rational hand check, a variant with a *unique* longest chord, and an example with
$c_p-c_a=0.0901416\ldots>(2-\sqrt3)/3$.

---------------------------------------------------------------------------------------------------------------------

## 1. The class of sets that (**) concerns

**Paper's setting** (arXiv:2305.15646, §3). $\Omega$ is a polygon without vertical sides. The length $\ell(t)$ of
the chord $E_t=\Omega\cap\{x=t\}$ is maximal at $t=0$, and the projection of $\Omega$ is $[-1,\omega]$ with
$\omega>0$. Then $Q=\Omega_0=\Omega\cap\{x\le0\}$, and $c_a,c_p$ are the $x$-coordinates of the centroids of $Q$ and
of $\partial Q$. Since $\Omega$ has no vertical sides, $\Omega_{-1}$ is a single point. The perimeter of $Q$
includes the right side $E_0$.

**What Part 1 (§5 of the paper) uses.**
- Lemma 2 (giving (3ineq1)) uses only convexity of $\Omega_0$ and the fact that $E_0$ is its right side.
- Lemma 3 (giving (a(t))) uses convexity.
- The step to (3ineq2) uses $\ell(t)\le\widetilde P(t)$ and the monotonicity in $z$.
- (3ineq3) applies (a(t)) with $\ell'$ replaced by $\ell$, which needs $\ell(t)\le\ell(0)$.
- Lemmas 1, 4, 5, 6 and the parallelogram are used only in Part 2.
So (**) concerns exactly the sets $\Omega_0$, and the only properties used are convexity, the normalization, and
the fact that $E_0$ is a longest vertical chord.

**Definition.** $\mathcal Q$ is the set of compact convex $Q\subset\{-1\le x\le0\}$ such that $Q\cap\{x=-1\}\ne\emptyset$,
$Q\cap\{x=0\}=E$ is a vertical segment of length $\ell>0$, and $Q$ lies in a strip whose two parallel boundary
lines pass through the endpoints of $E$. This is the class written in NOTE.md §2.

For $Q\in\mathcal Q$ write $U,L:[-1,0]\to\mathbb R$ for the upper and lower boundary functions.
$U$ is concave and $L$ convex. Both are continuous on $[-1,0]$: a concave upper semicontinuous function is
continuous on a closed interval. Both are absolutely continuous, with one-sided derivatives finite on $(-1,0)$.
Let $W=(U-L)/\ell$ be the normalized chord length.

**Lemma 0** [proved].
(a) Let $Q$ be compact convex in $\{-1\le x\le0\}$ with right side $E$. The following are equivalent:
(i) $E$ is a longest vertical chord of $Q$;
(ii) $W'_-(0)\ge0$;
(iii) $U'_-(0)\ge L'_-(0)$;
(iv) $Q$ lies in a strip whose parallel boundary lines pass through the endpoints of $E$.
(b) If $\Omega$ is admissible in the paper's setting, then $\Omega_0\in\mathcal Q$.
(c) Let $Q\in\mathcal Q$ be a polygon meeting $\{x=-1\}$ in one point, and let $p=(\omega,y_p)$ with $\omega>0$ lie in
the open strip of (iv). Then $\Omega:=Q\cup\mathrm{conv}(E\cup\{p\})$ is admissible in the paper's setting, and $\Omega_0=Q$.
(d) The supremum of $c_p-c_a$ is the same over $\mathcal Q$ as over the paper's class.

*Proof.*
(a) (i)⇔(ii): $W$ is concave, and a concave function on $[-1,0]$ is maximal at $0$ iff $W'_-(0)\ge0$.
(ii)⇔(iii) is immediate.
(iii)⇔(iv): for concave $U$ the chord slope $(U(0)-U(x))/(-x)$ is nonincreasing in $x$ and tends to $U'_-(0)$.
Hence $U(x)\le U(0)+kx$ for all $x\in[-1,0]$ iff $k\le U'_-(0)$. Similarly $L(x)\ge L(0)+kx$ for all $x$ iff
$k\ge L'_-(0)$. A common $k$ exists iff (iii) holds.
(b) Chords of $\Omega_0$ are chords of $\Omega$, so $E_0$ is a longest chord of $\Omega_0$. Apply (a).
(c) Let $T=\mathrm{conv}(E\cup\{p\})$; it lies in the strip $S$. Take $a\in Q$ and $b\in T$. The segment $[a,b]$ meets
$\{x=0\}$ at a point of $S\cap\{x=0\}=E$, so $[a,b]\subset Q\cup T$. Hence $\Omega$ is convex, and it is a polygon.
The sides of $\Omega$ are the sides of $Q$ other than $E$ (none is vertical: a vertical side could only lie on
$x=-1$, which $Q$ meets in one point) together with the two sides of $T$ at $p$ (not vertical since $\omega>0$).
The projection is $[-1,\omega]$. For $0<t\le\omega$, $\ell(t)=\ell(1-t/\omega)<\ell$. For $t\le0$, $\ell(t)\le\ell$ by the strip.
(d) Theorem A proves the upper bound on all of $\mathcal Q$. The sharpness sequence of §6.3 lies in the paper's class by (c). ∎

---------------------------------------------------------------------------------------------------------------------

## 2. K1: explicit examples (`code/k1_example.py`, log `k1_example.out`)

All admissibility checks below are exact rational arithmetic:
- strict convexity of $Q$ and $\Omega$ (cross products);
- no vertical side of $\Omega$;
- $\Omega\cap\{x=0\}=E_0$;
- all vertices of $\Omega$ lie between the two lines through the endpoints of $E_0$;
- $\Omega_{-1}$ is one point.

$A$ and $c_a$ are exact rationals. $c_p$ is a sum of square roots and is enclosed in 300-bit arb balls.

- **Example 1** [proved]. $Q_1$ and $\Omega$ are as in §0 (parameters $s=1$, $t=\tfrac15$, $\ell=100$; the vertical
  left side of the pentagon is replaced by the vertex $(-1,10)$). Here $A=\tfrac{679}{10}$,
  $c_a=-\tfrac{79301}{203700}$, and
  $$c_p-c_a-\tfrac1{12}=0.00541381511570534758\ldots>0\quad\text{(certified; arb radius }3.4\cdot10^{-23}).$$
  *Hand check without ball arithmetic.* The edge lengths are
  $$\tfrac{\sqrt{1000001}}{100},\quad\tfrac{79}{100},\quad\tfrac{\sqrt{10001}}5,\quad100,\quad\tfrac{99}{100}\sqrt{10001},\quad\tfrac{\sqrt{1210001}}{100}.$$
  Use the bounds
  $$100.004999<\sqrt{10001}<100.005,\quad 1000.0004999<\sqrt{1000001}<1000.0005,\quad 1100.000454<\sqrt{1210001}<1100.000455,$$
  each checked by squaring. Every edge midpoint has $x\le0$, so $c_p\ge(\sum_i \overline L_i\bar x_i)/(\sum_i\underline L_i)$,
  where $\overline L_i,\underline L_i$ are the upper and lower length bounds and $\bar x_i$ the midpoint abscissae.
  This gives $c_p\ge-\tfrac{289490439009}{963183833396}$ and $c_p-c_a-\tfrac1{12}\ge0.0054138>0$, in exact rationals.
  Note that $\ell(t)=100$ on $[-\tfrac15,0]$, so the longest chord is not unique. That is allowed: the paper only
  needs $\ell(0)=\max\ell$.
- **Example 1′** [proved]. Move the vertex $(-\tfrac15,0)$ to $(-\tfrac15,\tfrac1{10})$. Then
  $L'(0-)=99.5<100=U'(0-)$, so $E_0$ is the **unique** longest chord. This gives
  $c_p-c_a=0.08865074788771634368258\ldots>\tfrac1{12}$ (certified).
- **Example 2** [proved]. Parameters $s=\tfrac{21}{20}$, $t=\tfrac{11}{50}$, $\ell=1000$, $\delta=\tfrac1{1000}$.
  The vertices are
  $$(-1,\tfrac{181}2),\ (-\tfrac{999}{1000},0),\ (-\tfrac{11}{50},0),\ (0,231),\ (0,1231),\ (-\tfrac{999}{1000},\tfrac{3641}{20}),$$
  with apex $(1,1781)$ and strip slope $1050$. This gives
  $$c_p-c_a=0.09014164048882259604693\ldots,\qquad c_p-c_a-\tfrac{2-\sqrt3}3=0.000825243011781\ldots>0\ \text{(certified)},$$
  a finite polygon beating every unsheared wide-limit shape.
- **Example 3** [proved]. The openness checker's pentagon $(-1,0),(-\tfrac29,0),(0,\tfrac{700}3),(0,\tfrac{3700}3),(-1,\tfrac{550}3)$,
  which has a vertical left side and so lies in $\mathcal Q$ but not in the paper's polygon class:
  $c_p-c_a=0.0901876894473013087777473\ldots$ (certified, arb radius $3.3\cdot10^{-32}$).

---------------------------------------------------------------------------------------------------------------------

## 3. Boundary functions and the lifting lemma (finite $\ell$, slanted strips)

Let $Q\in\mathcal Q$. Translating vertically, $E=\{0\}\times[0,\ell]$. Put $\varepsilon=1/\ell$ and use right derivatives
$$u:=U'_+/\ell \text{ (nonincreasing)},\qquad \lambda:=L'_+/\ell \text{ (nondecreasing)},\qquad\text{on }(-1,0).$$
Then $W(0)=1$, $W(-1)\ge0$, $W'=u-\lambda$ a.e., and by Lemma 0(a), $u(x)\ge U'_-(0)/\ell\ge L'_-(0)/\ell\ge\lambda(x)$.
The boundary $\partial Q$ consists of the two graphs, $E$ (length $\ell$, at $x=0$) and the left segment
(length $\ell W(-1)$, at $x=-1$). The graphs have length elements $\sqrt{1+U'^2}=\ell\sqrt{\varepsilon^2+u^2}$, and
similarly for $L$. Hence
$$\frac{P}{\ell}=1+W(-1)+\int_{-1}^0\!\big(\sqrt{\varepsilon^2+u^2}+\sqrt{\varepsilon^2+\lambda^2}\big)dx,\qquad
\frac{P\,c_p}{\ell}=-W(-1)+\int_{-1}^0\! x\big(\sqrt{\varepsilon^2+u^2}+\sqrt{\varepsilon^2+\lambda^2}\big)dx,$$
$$c_a=\frac{\int xW}{\int W}. \tag{3.1}$$

**The abstract (wide-limit) class.** Let $\mathcal C$ be the set of pairs $(w,h)$ of functions $(-1,0)\to[0,\infty)$
such that $h$ is nondecreasing, $w+h$ is nonincreasing, and $\int_{-1}^0w\le1$. It follows that $w$ is nonincreasing.
Put
$$W(x)=1-\int_x^0w,\qquad A=\int W,\qquad M_a=\int xW,\qquad H=\int h,\qquad X=\int xh,$$
$$J_0(w,h):=\frac{-A+2X}{2+2H}-\frac{M_a}{A}.$$
Note $A\ge\tfrac12$: by Chebyshev's inequality $\int(1+x)w\le\tfrac12\int w$.

**Lemma R1 (lifting)** [proved]. Let $g_\mp(y)=\sqrt{\varepsilon^2+y^2}\mp y$. So $g_-$ is decreasing, $g_+$ is
increasing, and both are positive. For $Q\in\mathcal Q$ put
$$w:=u-\lambda,\qquad h:=\tfrac12\big(g_-(u)+g_+(\lambda)\big).$$
Then $(w,h)\in\mathcal C$, $h>0$ on $(-1,0)$, and $c_p(Q)-c_a(Q)=J_0(w,h)$.

*Proof.*
- $w\ge0$ by the inequality above, and $\int w=1-W(-1)\le1$.
- $h$ is nondecreasing: $u$ is nonincreasing and $g_-$ decreasing, so $g_-(u)$ is nondecreasing; $g_+(\lambda)$ is
  nondecreasing because $\lambda$ is nondecreasing and $g_+$ increasing.
- $w+h=\tfrac12\big(g_+(u)+g_-(\lambda)\big)$, and both terms are nonincreasing. So $(w,h)\in\mathcal C$.
- The densities match: $\sqrt{\varepsilon^2+u^2}+\sqrt{\varepsilon^2+\lambda^2}=(u-\lambda)+g_-(u)+g_+(\lambda)=w+2h$.
- Insert this into (3.1). Use $\int w=1-W(-1)$, and $\int xw\,dx=W(-1)-A$ (integration by parts; $W$ is absolutely
  continuous). This gives $P/\ell=2+2H$ and $Pc_p/\ell=-A+2X$. ∎

*Remarks.*
- The lemma covers all $\ell\in(0,\infty)$ and every strip slope at once.
- Finite width acts like an extra shear, so **finite $\ell$ can never beat the wide-limit problem**.
- As $\varepsilon\to0$, $h\to u_-+\lambda_+$. With a horizontal strip $h\to0$, and one recovers the catalog's formula
  $c_p=-\tfrac12\int W$.

---------------------------------------------------------------------------------------------------------------------

## 4. The wide-limit variational problem $\sup_{\mathcal C}J_0$: reduction to a moment problem

Use the variable $r=1+x\in[0,1]$. For a finite Borel measure $n$ on $[0,1]$ put $m_k=\int r^k\,dn$ and
$$A_n=1-\tfrac{m_2}2,\qquad M_n=-\tfrac12+\tfrac{3m_2-m_3}6,\qquad H_n=m_0-m_1,\qquad X_n=-\tfrac12(m_0-2m_1+m_2),$$
$$\Psi(n)=\frac{-A_n+2X_n}{2+2H_n}-\frac{M_n}{A_n}.$$
If $m_1\le1$ then $A_n\ge\tfrac12$.

**Lemma R2** [proved]. For every $(w,h)\in\mathcal C$ there is a finite measure $n'$ on $[0,1]$ with
$\int r\,dn'\le1$, $A_{n'}=A$, $H_{n'}=H$, $X_{n'}=X$ and $M_{n'}\le M_a$. Hence $J_0(w,h)\le\Psi(n')$.
Moreover $n'=m_h+\beta\delta_1$, where $m_h$ is the measure defined below (so $h(x)=m_h([0,1+x])$ a.e.) and $\beta\ge0$.

*Proof.*
1. *Normalize.* Replace $w,h$ by their right-continuous versions. This changes no integral and preserves all
   monotonicity properties.
2. *Boundedness.* $h$ is bounded: for any $x_0\in(-1,0)$ and $x\ge x_0$, $h(x)\le(w+h)(x_0)$.
3. *Stieltjes representations.* Let $\mu_h$ be the Stieltjes measure of $h$ on $(-1,0)$, so $h(x)=h_0+\mu_h((-1,x])$
   with $h_0=h(-1+)$. Let $\mu_w$ be the ($\sigma$-finite) Stieltjes measure of $-w$, so $w(x)=w_0+\mu_w((x,0))$ with
   $w_0=w(0-)\ge0$. Since $w+h$ is nonincreasing, $\mu_w((a,b])-\mu_h((a,b])=(w+h)(a)-(w+h)(b)\ge0$. Hence
   $\mu_w\ge\mu_h$ on $(-1,0)$.
4. *Measures in $r$.* Push forward by $r=1+y$, and set $m_w=\mu_w+w_0\delta_1$ on $(0,1]$ and $m_h=h_0\delta_0+\mu_h$
   on $[0,1)$. Then $w(x)=m_w(\{r>1+x\})$ and $h(x)=m_h(\{r\le1+x\})$.
5. *Moments (Tonelli).*
   $$1-A=\int(1+x)w=\int\tfrac{r^2}2dm_w,\qquad M_a+\tfrac12=\tfrac12\int(1-x^2)w=\int\tfrac{r^2(3-r)}6dm_w,\qquad \int w=\int r\,dm_w\le1,$$
   $$H=\int(1-r)\,dm_h,\qquad X=-\tfrac12\int(1-r)^2dm_h.$$
   The second identity uses $\int_{-1}^{r-1}(1-x^2)dx=r^2-r^3/3$.
6. *Free part.* $m_f:=m_w-m_h|_{(0,1)}\ge0$ on $(0,1]$. This is a well-defined measure because $m_h$ is finite.
   Put $\beta=\int r^2dm_f\le\int r^2dm_w=2(1-A)\le1$ and $n'=m_h+\beta\delta_1$. Then:
   - $\int r^2dn'=\int r^2dm_w$ (the atom $h_0\delta_0$ contributes nothing);
   - $\int r^2(3-r)dn'=\int_{(0,1)}r^2(3-r)dm_h+2\beta\le\int r^2(3-r)dm_w$, using $2r^2\le r^2(3-r)$;
   - $\int r\,dn'\le\int r\,dm_w\le1$, using $r^2\le r$;
   - $H$ and $X$ are unchanged, because the atom at $r=1$ contributes $0$ to $1-r$.
7. *Conclusion.* $\Psi$ is decreasing in $M$, and $A$, $H$, $X$ are unchanged. ∎

(Intuition: every "h-step", i.e. extra boundary length on $[z,0]$ created by a shear, forces a kink of $W$ at the
same point. Kinks of $W$ that are not used by $h$ are best moved to $x=0$, which makes that part of $W$ linear.)

**Lemma R3 (Markov–Krein upper principal representation)** [proved]. Let $n'$ be finite on $[0,1]$. There are
$\alpha,\beta'\ge0$ and $r_0\in[0,1)$ such that $n^*=\alpha\delta_{r_0}+\beta'\delta_1$ has the same $m_0,m_1,m_2$
as $n'$ and $m_3(n^*)\ge m_3(n')$. Equality holds iff $n'$ is supported on $\{r_0,1\}$. Hence $\Psi(n')\le\Psi(n^*)$,
because $\partial\Psi/\partial m_3=1/(6A)>0$, and the constraint $m_1\le1$ is preserved.

*Proof.*
- If $\int(1-r)^2dn'=0$, then $n'=m_0\delta_1$ already has this form.
- Otherwise put $r_0=\frac{m_1-m_2}{m_0-m_1}$, $\alpha=\frac{(m_0-m_1)^2}{m_0-2m_1+m_2}$ and $\beta'=m_0-\alpha$.
  Then $r_0\ge0$ since $m_1\ge m_2$. Also $r_0<1$ iff $\int(1-r)^2dn'>0$, and $\beta'\ge0$ iff $m_1^2\le m_0m_2$
  (Cauchy–Schwarz). The first three moments match by direct substitution.
- Let $p(r)=(r-r_0)^2(r-1)$. Then $p\le0$ on $[0,1]$, $p$ vanishes exactly at $r_0$ and $1$, and $p-r^3$ has degree $\le2$.
- Therefore $m_3(n')=\int p\,dn'-\int(p-r^3)dn'\le-\int(p-r^3)dn^*=m_3(n^*)$. ∎

So $\sup_{\mathcal C}J_0\le\sup\Psi$ over two-atom measures. Writing $s=\alpha$, $t=1-r_0\in(0,1]$ and $c=\beta'$,
the constraint becomes $s(1-t)+c\le1$, and
$$J(s,t,c):=\Psi(s\delta_{1-t}+c\delta_1)=-\frac{3c^2-4cst+6cs-4c+s^2t^4-4s^2t+3s^2+4st^3-4s}{12(1+st)\,(2-c-s(1-t)^2)} .\tag{4.1}$$
Here $H=st$, $X=-st^2/2$, $A=1-\tfrac{s(1-t)^2}2-\tfrac c2$, and $M=-\tfrac12+\tfrac{s(1-t)^2(2+t)}6+\tfrac c3$.
These are exactly the wide-limit ($\varepsilon\to0$) values for normalized slopes $u\equiv s+c$ and
$\lambda=s\,\mathbf 1_{(-t,0)}$: then $w=c+s\mathbf 1_{(-1,-t)}$, $h=s\mathbf 1_{(-t,0)}$, and $n'=n^*$. Formula (4.1) is
checked symbolically against an independent direct derivation in `exact_algebra.py`.

---------------------------------------------------------------------------------------------------------------------

## 5. The finite-dimensional problem (Lemma F)

**Pentagon face $c=0$** [proved, exact algebra in `exact_algebra.py`]:
$$J(s,t,0)=\frac{s(1-t)\,[\,4(1+t+t^2)-s(1-t)(3+2t+t^2)\,]}{12(1+st)\,(2-s(1-t)^2)} .$$
Its derivatives are $\partial_sJ=-12(t-1)E_s/d^2$ and $\partial_tJ=12sE_t/d^2$, where $d=12(1+st)(s(1-t)^2-2)$ and
$$E_s=3s^2t^5-s^2t^4+2s^2t^3+2s^2t^2-9s^2t+3s^2+4st^3+4st^2+4st-12s+8t^2+8t+8,$$
$$E_t=s^3(t^6-4t^5+3t^4+8t^3-17t^2+12t-3)+s^2(2t^5-20t^4+12t^3+16t^2-22t+12)+s(4t^4-40t^3+12t^2+8t-8)-24t^2 .$$
Facts, all exact:
- $\mathrm{Res}_s(E_s,E_t)=576\,t^2(t-1)^2(t+1)(2t+1)(t^2+1)^4\,p_6(t)$, where
  $$p_6(t)=t^6+2t^5+8t^4+6t^3+7t^2+16t-4 .$$
- $p_6$ is irreducible, with exactly one root $t^*\in(0,1)$ (Sturm).
- With $\sigma(t)=(t^5-3t^4+5t^3-19t^2+48t+28)/36$, both $E_s(\sigma(t),t)$ and $E_t(\sigma(t),t)$ vanish identically
  modulo $p_6$. So $(s^*,t^*)=(\sigma(t^*),t^*)$ is an exact critical point.
- $\kappa:=J(s^*,t^*,0)$ is a root of the sextic of Theorem A, computed as $\mathrm{Res}_t\big(p_6,\ \mathrm{num}-k\cdot\mathrm{den}\big)$.
  That sextic is irreducible, and its only real roots lie in $(-1,0)$ and $(0,\tfrac14)$.
- The minimal polynomial of $s^*$ is $6S^6-10S^5-36S^4+136S^3-103S^2+12S-8$.
- The minimal polynomial of $a^*=1-s^*(1-t^*)$ is $a^6-6a^5-19a^4-34a^3+27a^2-20a+3$.

**Lemma F** [proved, computer-assisted]. On $F=\{s\ge0,\ 0\le t\le1,\ c\ge0,\ s(1-t)+c\le1\}$,
$J(s,t,c)\le\kappa$, with equality iff $(s,t,c)=(s^*,t^*,0)$.

*Proof.*

**(i) The face $t=1$ (pure shear).** From (4.1),
$$J(s,1,c)=\frac{c(4-3c-2s)}{12(1+s)(2-c)}\le\frac{c(4-3c)}{12(2-c)}\le\frac{2-\sqrt3}3<\kappa .$$
The first inequality is equivalent to $(6-3c)s\ge0$. The second is a one-variable maximum, attained at $c=2-2/\sqrt3$.

**(ii) The region $st\ge8$** (analytic; used in certificate 2). Since $m_3\le m_2$ gives $c_a\ge-\tfrac12$,
$$J\le c_p+\tfrac12=\frac{(1-A)+t\cdot s(1-t)}{2(1+st)}\le\frac{3/2}{2(1+st)}\le\tfrac1{12}<\kappa .$$

**(iii) The region $t<1$.** Put $m=s(1-t)$. This maps $F\cap\{t<1\}$ bijectively onto the prism
$D=\{0\le m,\ 0\le c,\ m+c\le1,\ 0\le t<1\}$, and $J=\mathrm{Num}/\mathrm{Den}$ with
$$\mathrm{Num}=(1-t)\,[\,4m(1+t+t^2)-m^2(3+2t+t^2)+4c-3c^2\,]-cm(6-4t),\qquad
\mathrm{Den}=12(1-t+mt)(2-c-m(1-t)).$$
$\mathrm{Den}>0$ except on the segment $\{m=0,t=1\}$. Set $\Phi:=\kappa\,\mathrm{Den}-\mathrm{Num}$, a polynomial of
degree 5. We must show $\Phi>0$ on $D\setminus\{p^*\}$, where $p^*=(m^*,t^*,0)$ and $m^*=s^*(1-t^*)$.
This is done twice, with independent code and coordinates, in python-flint (arb) ball arithmetic.
All box endpoints are dyadic. The value of $\kappa$ is enclosed by a ball computed from a rational isolating
interval of $t^*$ of width $10^{-34}$.

*Certificate 1* (`certify_bb.py`, log `certify_bb.out`). Coordinates $(m,t,g)\in[0,1]^3$ with $c=(1-m)g$.
- *Slab $m\le2^{-11}$.* Here $\Phi=(1-t)\Phi_1+m\Phi_2$ exactly, with
  $$\Phi_2=24\kappa+2c(1-6\kappa),$$
  $$\Phi_1=3c^2+12c\kappa m-12c\kappa+4cm-4c-12\kappa m^2t+12\kappa mt-36\kappa m+24\kappa+m^2t^2+2m^2t+3m^2-4mt^2-4mt-4m .$$
  The certificate verifies $\Phi_1>0$ and $\Phi_2>0$ on the slab (1929 boxes). So $\Phi>0$ there, except on the
  segment $m=0$, $t=1$, which is not in $D$.
- *Box $B=[\tfrac{835}{1024},\tfrac{837}{1024}]\times[\tfrac{227}{1024},\tfrac{229}{1024}]\times[0,2^{-6}]$ (in $g$).*
  - $p^*$ is certified to lie in the interior.
  - $\partial_c\Phi>0$ on $B$, so $\Phi(m,t,c)\ge\Phi(m,t,0)$.
  - The Hessian of $\Phi(\cdot,\cdot,0)$ is positive definite on the $(m,t)$-projection $B_2$: entry $\Phi_{mm}>0$
    and determinant $>0$, both certified (302 sub-boxes).
  - $\Phi(p^*)=0$ and $\partial_m\Phi(p^*)=\partial_t\Phi(p^*)=0$ exactly. Indeed
    $\nabla_{(m,t)}\Phi=(\kappa-J)\nabla_{(m,t)}\mathrm{Den}-\mathrm{Den}\,\nabla_{(m,t)}J$, and at $p^*$ both
    $J=\kappa$ and $\nabla_{(m,t)}J(\cdot,\cdot,0)=0$.
  - Taylor's formula with integral remainder on the convex set $B_2$ then gives $\Phi(\cdot,\cdot,0)>0$ on
    $B_2\setminus\{p^*\}$.
- *Rest of the cube.* A centered (mean-value) enclosure $\Phi(x_0)+\nabla\Phi(\text{box})\cdot(\text{box}-x_0)$ is
  certified $>0$ on 113,105 boxes (maximum depth 40). The smallest certified lower bound is $4.9\cdot10^{-10}$.
- *Robustness.* A rerun with slab $m\le2^{-12}$ and the smaller box
  $B=[\tfrac{1670}{2048},\tfrac{1673}{2048}]\times[\tfrac{455}{2048},\tfrac{458}{2048}]\times[0,2^{-7}]$ also succeeds.

*Certificate 2* (`certify_bb2.py`, log `certify_bb2.out`). Original coordinates $(s,t,c)\in[0,16]\times[0,1]\times[0,1]$.
- The polynomial is re-derived from the moment formulas: $\Phi'=2A(1+H)\kappa-[(-A+2X)A-2(1+H)M]$.
- Boxes with $s_{lo}(1-t_{hi})+c_{lo}>1$ (infeasible) or $s_{lo}t_{lo}>8$ (covered by (ii)) are discarded; there are 2532.
- A box around $(s^*,t^*,0)$ of side $2^{-9}$ in $(s,t)$ and $2^{-9}$ in $c$ is handled by the same Hessian and
  $\partial_c$ argument.
- 143,665 boxes are certified $\Phi'>0$.
- On $F\cap\{st\le8\}$ one has $s\le16$, so this covers $F$.
- There is no degenerate corner in these coordinates, because $2A(1+H)\ge1$.

Certificate 1 together with (i), or certificate 2 together with (ii), proves Lemma F. Certificate 1 needs (i)
because the face $t=1$ of $F$ collapses to the segment $\{m=0,t=1\}$, where $\mathrm{Den}=\Phi=0$. ∎

**The ridge** [numerical, `ridge_profile.py`]. $K(c)=\max_{s,t}J(s,t,c)$ decreases almost linearly from $\kappa$ at
$c=0$ to the trapezoid value $(2-\sqrt3)/3$ at $c=2-2/\sqrt3$, $m\to0$. Near $c=0$, $\kappa-K(c)\approx1.35\cdot10^{-3}c$.
So the extra-slope direction $c$ is only weakly suboptimal. This is why the certificate needs deep subdivision near
$p^*$ (maximum depth 40, i.e. boxes of side about $2^{-13}$).

---------------------------------------------------------------------------------------------------------------------

## 6. Proof of Theorem A

**6.1 Upper bound.** For $Q\in\mathcal Q$,
$$c_p-c_a=J_0(w,h)\le\Psi(n')\le\Psi(n^*)=J(s,t,c)\le\kappa ,$$
by Lemmas R1, R2, R3 and F in turn. The case $r_0=0$ is $t=1$, covered by F(i). [proved, computer-assisted step: F]

**6.2 Non-attainment** [proved]. Suppose $c_p-c_a=\kappa$ for some $Q$.
- Equality in F forces $n^*=s^*\delta_{r^*}$ with $r^*=1-t^*$.
- $\Psi$ is strictly increasing in $m_3$, so equality in R3 forces $n'$ to be supported on $\{r^*,1\}$. Since $m_0$
  and $m_1$ agree, $n'=n^*$.
- By Lemma R2, $n'=m_h+\beta\delta_1$. Hence $\beta=0$ and $m_h=s^*\delta_{r^*}$, i.e. $h=s^*\mathbf 1_{[-t^*,0)}$ a.e.
- This contradicts $h>0$ on $(-1,0)$ from Lemma R1. ∎

**6.3 Sharpness** [proved]. Fix $s>0$, $t\in(0,1)$ with $a:=1-s(1-t)>0$. Let $P_\ell$ be the pentagon
$$(-1,0),\ (-t,0),\ (0,s\ell t),\ (0,s\ell t+\ell),\ (-1,a\ell).$$
Its upper side and lower-right side lie on the lines $y=s\ell t+\ell+s\ell x$ and $y=s\ell t+s\ell x$, so
$P_\ell\in\mathcal Q$, with strip slope $s\ell$. For it, $u\equiv s$ and $\lambda=s\mathbf 1_{(-t,0)}$, so
$w=s\mathbf 1_{(-1,-t)}$. Since $0<g_-(s)\le\varepsilon$ and $0<g_+(\lambda)-2\lambda_+\le\varepsilon$, we get
$\|h-s\mathbf 1_{(-t,0)}\|_\infty\le\varepsilon$. Hence $H\to st$ and $X\to-st^2/2$, and
$c_p-c_a=J_0(w,h)\to J(s,t,0)$ as $\ell\to\infty$.

For the paper's class, replace the left side by the vertex $(-1,a\ell/2)$, with neighbours $(-1+\delta,0)$ and
$(-1+\delta,a\ell+s\ell\delta)$, and add an apex as in Lemma 0(c). The value is continuous in $\delta\to0$.
With $(s,t)=(s^*,t^*)$ the supremum $\kappa$ follows. [numerical: for the exact optimal pentagon,
$\kappa-(c_p-c_a)=0.09875/\ell+O(\ell^{-2})$ (`approach_rate.out`).]

---------------------------------------------------------------------------------------------------------------------

## 7. The extremal configuration and the mechanism

Optimizer data [proved, exact algebra plus 40-digit evaluation; `optimizer_data.out`]:

| quantity | value |
|---|---|
| $t^*$ (position of the kink) | 0.22282105163041863839381517857 |
| $s^*$ (normalized strip slope) | 1.05001510736252727978460405652 |
| $a^*=W(-1)$ (left side / $\ell$) | 0.18395036308781798098959257994 |
| $A^*/\ell$ | 0.68289170068360583706636929437 |
| $P^*/\ell$ | 2.46793094090069052154839327292 |
| $c_a^*$ | −0.38811668860369448604227886957 |
| $c_p^*$ | −0.29783010564562420515326477852 |

In coordinates $(x,y/\ell)$ with $\ell\to\infty$, the limit shape is a pentagon:
- the top side is on $L_+$ (slope $s^*\ell$);
- the lower boundary is horizontal on $[-1,-t^*]$ and then runs along $L_-$;
- the left side is vertical, of length $a^*\ell$.

**Mechanism.** In the wide limit the boundary density is $W'+2h$, where $h$ is the half-excess created by the shear.
- Unsheared ($h\equiv0$): $c_p=-\tfrac12\int W$, and the best is the trapezoid with $c_p-c_a=(2-\sqrt3)/3$.
  This is also proved here: with $h\equiv0$, Lemma R2 gives $n'=\beta\delta_1$, i.e. $s=0$, and
  $J(0,t,c)=c(4-3c)/(12(2-c))\le(2-\sqrt3)/3$ as in F(i).
- Shearing adds boundary length on the right ($h=s$ on $[-t,0]$, density $2s$) and removes it on the left: on
  $[-1,-t]$ the lower boundary is horizontal, so its length is $O(1)$ instead of $O(\ell)$.
- The constraint "$w+h$ nonincreasing" forces a kink of $W$ wherever $h$ jumps.
- The optimum uses exactly one such kink and no free slope ($c=0$).

The catalog's numerics (0.0902866 sheared limit, 0.09019 pentagon) agree with $\kappa$ and with Example 3.

---------------------------------------------------------------------------------------------------------------------

## 8. Numerical evidence (not used in any proof)

- [numerical] `test_reduction.py`: the identity of Lemma R1 holds to $3.5\cdot10^{-31}$ on 3000 random admissible
  polygons ($\ell\in[0.03,3000]$, strip slopes up to $\pm3\ell$, vertical left sides allowed).
- [numerical] `test_moment_chain.py`: on 2000 random polygons, $c_p-c_a=J_0\le\Psi(n')\le\Psi(n^*)\le\kappa$, with all
  violations at rounding level ($\le1.3\cdot10^{-30}$).
- [numerical] `polygon_search.py`: Nelder–Mead with 80–150 random restarts per size, over admissible polygons with
  $N\in\{1,2,3,4,6\}$ pieces, free shear and free $\varepsilon=1/\ell\in[0,2]$. The value is computed through the
  identity of Lemma R1. Best value $0.0902832<\kappa$, always at $\varepsilon\approx0$. This is consistent with the
  theorem; the optimizer is crude for $N\ge4$.
- [numerical] The grid and SLSQP scans of $J(s,t,c)$ that located the maximizer before the proof.

---------------------------------------------------------------------------------------------------------------------

## 9. Claim ledger

| id | claim | tag | where |
|---|---|---|---|
| A0 | (**) concerns exactly $\mathcal Q$ (Part 1 uses only convexity, normalization, longest chord); sup over the paper's class = sup over $\mathcal Q$ | [proved] | §1, Lemma 0 |
| K1 | Example 1 is admissible (paper's setting, no vertical sides) and $c_p-c_a=0.0887471\ldots>1/12$; Example 2 gives $0.0901416\ldots>(2-\sqrt3)/3$ | [proved] (exact rational checks + arb; also a hand rational check for Ex. 1) | §2 |
| R1 | finite $\ell$ and any shear lift to $\mathcal C$ with the same value | [proved] | §3 |
| R2 | $J_0\le\Psi(n')$ (measure representation, free kinks moved to $x=0$) | [proved] | §4 |
| R3 | $\Psi(n')\le\Psi(n^*)$, $n^*$ two-atom (Markov–Krein) | [proved] | §4 |
| F | $J(s,t,c)\le\kappa$ on $F$, equality only at $(s^*,t^*,0)$ | [proved, computer-assisted; two certificates] | §5 |
| T | $\sup(c_p-c_a)=\kappa$, unique positive root of $360k^6+1992k^5+3876k^4-1890k^3+129k^2+34k-3$; not attained | [proved, computer-assisted via F] | §6 |
| T′ | unsheared wide-limit (horizontal strip, $h\equiv0$) value is $(2-\sqrt3)/3$ | [proved] | §7 |
| G | Galois group of the minimal polynomial is $S_6$ | [computed by sympy; not used] | §0 |
| N1 | finite-$\ell$ deficit of the optimal pentagon $\approx0.09875/\ell$ | [numerical] | §6.3 |
| N2 | ridge $K(c)$ | [numerical] | §5 |

There is no missing lemma, provided audit accepts the ball-arithmetic certificate.

---------------------------------------------------------------------------------------------------------------------

## 10. Guide for the hostile auditor and blind reconstructor

Places where an error could hide:
1. **Lemma R1.** Check the two monotonicity claims for $h$ and $w+h$, and the identity
   $\sqrt{\varepsilon^2+u^2}+\sqrt{\varepsilon^2+\lambda^2}=w+2h$. Check that $w\ge0$ really is the strip condition
   (Lemma 0(a)) and that no sign assumption on $u,\lambda$ is used. None is: the shear and the width are absorbed together.
2. **Lemma R2.** Check the Stieltjes bookkeeping: atoms $h_0$ at $r=0$ and $w_0$ at $r=1$, and $\mu_w$ possibly
   infinite near $r=0$ while all moments used have $k\ge1$ or come from finite measures. Check the inequalities
   $2r^2\le r^2(3-r)$ and $r^2\le r$, and that $H,X$ do not see the atom at $1$.
3. **Lemma R3.** This is classical. The equality case is used for non-attainment.
4. **Lemma F.** Re-run `certify_bb.py` and `certify_bb2.py` (about 30 s each). The certificates are independent:
   different coordinates, different polynomial derivations, different corner handling. Things to check:
   - the region logic (boxes skipped only if certified in B or in the slab, or discarded as infeasible);
   - the centered-form enclosure;
   - that $\kappa$ enters as a rigorous ball;
   - the exactness of $\Phi(p^*)=\nabla\Phi(p^*)=0$ (`exact_algebra.py` asserts
     $E_s(\sigma,t)\equiv E_t(\sigma,t)\equiv0\bmod p_6$).
5. **Class.** Polygons with a vertical left side, such as the pentagons, are in $\mathcal Q$ but not in the paper's
   class. Sharpness is therefore stated with the hexagon modification (Lemma 0(c), §6.3).

Smallest independent checks for a reconstructor:
- (a) Verify (4.1) from the pentagon/hexagon family directly.
- (b) Verify that the $c=0$ critical point satisfies $p_6(t^*)=0$.
- (c) Check numerically that no random $(W,h)\in\mathcal C$ exceeds $\kappa$.

---------------------------------------------------------------------------------------------------------------------

## 11. Files and reproduction (`targets/nry-constant/code/`)

Run from that directory with `python3 <file>`. Environment: sympy 1.14, mpmath 1.3, numpy, scipy 1.18, python-flint 0.9.

| file | purpose |
|---|---|
| `geom.py` | polygon centroids; value via Lemma R1 |
| `test_reduction.py` | identity test of R1 |
| `test_moment_chain.py` | chain test of R1–R3 |
| `exact_algebra.py` / `.out` | exact symbolic computations: (4.1), compact form, $\Phi$, critical equations, resultants, $\sigma$, minimal polynomials, Sturm counts |
| `certify_bb.py` / `.out` | certificate 1 for Lemma F |
| `certify_bb2.py` / `.out` | certificate 2 for Lemma F |
| `k1_example.py` / `.out` | K1 examples with exact admissibility checks, arb enclosures, rational hand check |
| `optimizer_data.py`, `approach_rate.py`, `ridge_profile.py`, `polygon_search.py` | data and evidence |

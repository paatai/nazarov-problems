# Hostile audit — target `nry-constant`, claims K1 and K2 of `constructor_A.md`

Audited version: `constructor_A.md` of 2026-12-06 06:46 UTC (32341 bytes, sha256 prefix `ff43d9406f25102d`), with its code in
`code/` (all files dated 06:05–06:44 UTC). Source: Nazarov–Ryabogin–Yaskin, arXiv:2305.15646 (`data/src/P139/Paper.tex`).
The audit's own code and logs are in `audit_code/`. No git write command was run.

## Verdicts

| claim | verdict |
|---|---|
| **K1**: the hexagon $Q_1$ with vertices $(-1,10),(-\frac{99}{100},0),(-\frac15,0),(0,20),(0,120),(-\frac{99}{100},21)$ is admissible in the paper's setting, with $c_p-c_a=0.0887471484\ldots>\frac1{12}$ | **VALID** |
| **K2**: $\kappa=\sup(c_p-c_a)=0.0902865829580702808890\ldots$, the unique positive root of $360k^6+1992k^5+3876k^4-1890k^3+129k^2+34k-3$, not attained | **VALID** (computer-assisted in Lemma F only) |

No fatal error was found, and no fix is needed for either claim. §9 lists a few remarks that do not block validity.

The only computer-assisted step is Lemma F (the 3-variable inequality $J\le\kappa$). It now has three certificates:
- the constructor's two certificates, re-run here with identical logs;
- an independent audit certificate. It uses a different method (elimination of $c$ by convexity plus a 1-D analysis of the
  face $c=0$), different coordinates and exact rational arithmetic.

---------------------------------------------------------------------------------------------------------------------

## 1. Is the class of sets right?

**Paper's setting** (`Paper.tex` lines 145–152 and 169–172):
- $\Omega$ is a polygon without vertical sides.
- Coordinates are chosen so that $\ell(t)$ is maximal at $x=0$ and the projection of $\Omega$ is $[-1,\omega]$ with $\omega>0$.
  The direction $\theta=e_1$ is fixed, so only a translation and a *uniform* scaling are used. $c_p-c_a$ scales linearly,
  and $\ell$ remains a free parameter.
- (**) is $c_p(0)-c_a(0)\le\frac16$ for $\Omega_0=\Omega\cap\{x\le0\}$, where the perimeter $P(0)$ includes $E_0$.

So the class for (**) is exactly $\{\Omega_0\}$ over all such $\Omega$. Three consequences:
- $\Omega_{-1}$ is a single point.
- $0$ is interior to the projection.
- Any maximizer of $\ell$ may be put at $0$; the paper does not require it to be unique.

Answers to the specific questions:
- **$\ell(0)=\max_t\ell(t)$, over the whole of $\Omega$.**
  - For the upper bound, the constructor uses only the *necessary* condition "$E_0$ is a longest chord of $Q$". Lemma 0(a)
    shows this is equivalent to the strip condition. I checked every equivalence: concavity of $W=(U-L)/\ell$, and
    monotonicity of the chord slopes of a concave function.
  - For the lower bound, Lemma 0(c) adds an apex $p$ in the open strip. Then $\ell(t)=\ell(1-t/\omega)<\ell$ for $t>0$, so
    $E_0$ is a longest chord of $\Omega$.
  - The convexity proof in Lemma 0(c) is correct: for $a\in Q$ and $b\in T$, the segment $[a,b]$ crosses $\{x=0\}$ inside
    $S\cap\{x=0\}=E$.
- **No vertical sides.**
  - The relaxed class $\mathcal Q$ of NOTE.md §2 also allows vertical left sides and non-polygons. This only enlarges the
    class, and the upper bound is proved on the larger class.
  - The sharpness sequence (hexagons plus apex) lies in the paper's own class. This is verified exactly in §7.
  - Hence $\sup$ over the paper's class $=\sup_{\mathcal Q}$ (Lemma 0(d)). No constraint is lost or added in a way that
    changes the value.
- **Projection $[-1,\omega]$ with left end at $-1$.** This holds for every example used (verified exactly). For $\mathcal Q$,
  $Q\subset\{-1\le x\le0\}$ and $Q\cap\{x=-1\}\neq\emptyset$ give projection $[-1,0]$.

---------------------------------------------------------------------------------------------------------------------

## 2. K1 — independent exact verification (`audit_code/k1_check.py`, log `k1_check.out`)

Method. Everything is in exact rationals (`gmpy2.mpq`), with my own implementation of each step:
- convex hull of $Q_1\cup\{(1,170)\}$ (monotone chain);
- clipping to $\{x\le0\}$;
- the chord function, and the set of slopes $k$ of parallel lines through both endpoints of $E_0$ that enclose $\Omega$;
- area and $c_a$ by the shoelace formula;
- square roots enclosed by `math.isqrt` with $2^{-220}$ resolution.

No floating point or ball library is used. The value is certified by the exact sign of $\sum_i L_i(\bar x_i-c_a-\text{target})$.

| check for $\Omega=\mathrm{conv}(Q_1\cup\{(1,170)\})$ | result |
|---|---|
| vertices of $\Omega$ | $(-1,10),(-\frac{99}{100},0),(-\frac15,0),(0,20),(1,170),(0,120),(-\frac{99}{100},21)$ |
| no vertical side; $\min x=-1$ at one vertex; $\max x=\omega=1$ | yes |
| $\Omega\cap\{x=0\}=\{0\}\times[20,120]$, $\ell=100$; $\ell(t)\le100$ at all breakpoints ($\ell$ is concave and piecewise linear) | yes |
| slopes of parallel support lines at the endpoints of $E_0$ | exactly $\{100\}$: $y=20+100x$, $y=120+100x$ |
| $\Omega\cap\{x\le0\}=Q_1$ | yes |
| $A$, $c_a$ | $\frac{679}{10}$, $-\frac{79301}{203700}$ (exact) |
| $c_p-c_a$ | $0.0887471484490386809149672747831344613\ldots$ (enclosure width $4\cdot10^{-71}$) |
| $c_p-c_a>\frac1{12}+0.0054$ | certified exactly |

The constructor's rational hand check ($c_p\ge-\frac{289490439009}{963183833396}$) is consistent with this enclosure.

The longest chord is **not unique**: $\ell\equiv100$ on $[-\frac15,0]$. The paper only asks that $\ell$ be maximal at $0$, so
this is allowed. If uniqueness is wanted, Example 1′ was also verified:
- feasible slopes $[\frac{199}{2},100]$;
- unique longest chord;
- $c_p-c_a=0.0886507478877163436825863633851590825\ldots>\frac1{12}$.

Example 2 is admissible, with $c_p-c_a=0.0901416404888225960469392669968345974\ldots>(2-\sqrt3)/3$ (exact). Example 3's value
$0.0901876894473013087777473809\ldots$ is confirmed. Example 3 has a vertical left side, so it lies in $\mathcal Q$ but not
in the paper's polygon class, as the constructor says.

---------------------------------------------------------------------------------------------------------------------

## 3. Lemma R1 (lifting): line by line

- **$w=u-\lambda\ge0$.** By concavity of $U$ and convexity of $L$, $U'_+(x)\ge U'_-(0)\ge k\ge L'_-(0)\ge L'_+(x)$.
  The common slope $k$ is used only here. There is no sign assumption on $u$ or $\lambda$, so every strip slope (any sign
  or size) and every $\ell\in(0,\infty)$ is covered.
- **Monotonicity.**
  - $h=\frac12(g_-(u)+g_+(\lambda))$ is nondecreasing.
  - $w+h=\frac12(g_+(u)+g_-(\lambda))$ is nonincreasing.
  - Both follow from $g_-$ decreasing, $g_+$ increasing, $u\downarrow$ and $\lambda\uparrow$.
- **Identities.**
  - $\sqrt{\varepsilon^2+u^2}+\sqrt{\varepsilon^2+\lambda^2}=w+2h$.
  - $P/\ell=1+W(-1)+\int(w+2h)=2+2H$.
  - $Pc_p/\ell=-W(-1)+\int x(w+2h)=-A+2X$, using $\int xw=W(-1)-A$.
- **Regularity.** This matters only for non-polygonal $Q$, but I checked it.
  - $U$ is upper semicontinuous (closed set) and concave, so it is continuous on $[-1,0]$.
  - $U$ is absolutely continuous even with a vertical tangent at $x=-1$: the derivative is monotone near the endpoint, so
    monotone convergence applies. Hence arc length $=\int\sqrt{1+U'^2}$ and the integration by parts are legitimate.
  - The strip forces $U'_-(0)$ and $L'_-(0)$ to be finite, so $h$ is bounded.
- **Does the relaxation lose or add a constraint?** $\mathcal C$ forgets $\varepsilon$, which can only *raise* the
  supremum. Tightness comes from explicit shapes (§7). The only finite-$\ell$ information that is used, $h>0$, is used
  correctly in the non-attainment argument.
- **Numerics** (`numerics_part1.out`, own code). On 20000 random admissible $Q$ the identity holds to $2.9\cdot10^{-15}$
  (double precision). The sample had $\ell\in[10^{-2},10^4]$, strip slopes of either sign and of size up to about $10\ell$,
  and pointed or vertical left ends; the largest value was $0.089313<\kappa$.

**Verdict on R1: correct.**

## 4. Lemmas R2 and R3 (moment reduction)

**R2.**
- *Moment formulas*, re-derived by Tonelli:
  - $1-A=\frac12\int r^2dm_w$;
  - $M_a+\frac12=\int\frac{r^2(3-r)}6dm_w$, using $\int_{-1}^{r-1}(1-x^2)dx=r^2-r^3/3$;
  - $\int w=\int r\,dm_w$;
  - $H=\int(1-r)dm_h$;
  - $X=-\frac12\int(1-r)^2dm_h$.
- *Domination.* $\mu_w\ge\mu_h$ holds on half-open intervals by monotonicity of $w+h$, hence on all Borel sets. $m_h$ is
  finite because $h$ is bounded, so $m_f\ge0$ is well defined.
- *The new measure.* With $n'=m_h+\beta\delta_1$:
  - $m_2$, $H$ and $X$ are unchanged (the atom at $1$ is invisible to $1-r$);
  - $M_{n'}\le M_a$, since $2r^2\le r^2(3-r)$;
  - $m_1(n')\le1$, since $r^2\le r$.
- $\Psi$ is decreasing in $M$ because $A>0$, so $J_0\le\Psi(n')$.

**R3** (self-contained; no external theorem with unverified hypotheses is used).
- The formulas $r_0=\frac{m_1-m_2}{m_0-m_1}$ and $\alpha=\frac{(m_0-m_1)^2}{m_0-2m_1+m_2}$ match $m_0,m_1,m_2$.
- $\beta'\ge0$ is equivalent to $m_0m_2\ge m_1^2$, by the identity $m_0(m_0-2m_1+m_2)-(m_0-m_1)^2=m_0m_2-m_1^2$.
- Comparison polynomial: $p=(r-r_0)^2(r-1)\le0$ on $[0,1]$, so $m_3(n^*)\ge m_3(n')$.
- $\partial\Psi/\partial m_3=1/(6A)>0$, so $\Psi(n')\le\Psi(n^*)$.
- Equality case: $n'$ is supported on $\{r_0,1\}$.
- The image domain is exactly $F=\{s\ge0,\ 0\le t\le1,\ c\ge0,\ s(1-t)+c\le1\}$. Including $t=0$ is harmless.

**Formula (4.1)** was re-derived in two independent ways (`derive_J.py`):
- as the $\ell\to\infty$ limit of $c_p-c_a$ for the explicit pentagons $(-1,0),(-t,0),(0,s\ell t),(0,s\ell t+\ell),(-1,\ell(1-s(1-t)-c))$,
  which lie in $\mathcal Q$ with upper slope $(s+c)\ell$;
- from the moment definitions of $\Psi$.

Both agree with (4.1). Also confirmed: the face formulas for $c=0$ and $t=1$; the bound $c_a\ge-\frac12$ (which is
$M+\frac A2=\frac{s(1-t)^2(1+2t)+c}{12}\ge0$); and $c_p+\frac12=\frac{(1-A)+ts(1-t)}{2(1+st)}\le\frac3{4(1+st)}$, which gives
F(ii).

So every value of $J$ on $F$ is a wide limit of genuine shapes, and $\sup_F J=\sup_{\mathcal Q}(c_p-c_a)$ once Lemma F holds.

**Verdict on R2 and R3: correct.**

---------------------------------------------------------------------------------------------------------------------

## 5. Lemma F (the certificate)

### 5.1 The constructor's certificates
I re-ran both (`/tmp` logs reproduced the `code/*.out` files exactly): 113,105 + 1,929 + 32 boxes, and 143,665 boxes. Code
review:
- **Domain coverage.** Certificate 1 uses the cube $(m,t,g)\in[0,1]^3$ with $c=(1-m)g$. This covers the prism, and the
  face $t=1$ of $F$ is handled analytically in F(i). Certificate 2 uses $[0,16]\times[0,1]\times[0,1]$. Boxes are dropped
  only when *entirely* infeasible or *entirely* in $st>8$, which F(ii) covers. $F\cap\{st\le8\}\subset\{s\le16\}$.
- **Rounding.** Box endpoints are dyadic and exact. `arb` comparisons are "certainly" comparisons: I tested that
  `arb("1e-30 +/- 2e-30") > 0` is False. `union` gives a tight outward ball (midpoint 0.5, radius $0.5+10^{-9}$ for
  $[0,1]$; the printout `[+/- 1.01]` is only a display artefact).
- **The bound is exactly $\kappa$, not slightly larger.** $\kappa$ enters as a ball that contains the true $J(\sigma(t^*),t^*,0)$.
  Away from $p^*$, positivity is certified for every $\kappa$ in the ball. Near $p^*$ the argument is: Hessian positive
  definite for every $\kappa$ in the ball, $\partial_c\Phi>0$, and $\Phi(p^*)=\nabla\Phi(p^*)=0$ at the true $\kappa$
  (exact). Together these give $J\le\kappa$ exactly.

No bug found.

### 5.2 Independent audit certificate (`audit_code/certify_F.py`, log `certify_F.out`; mutation tests `test_certify_F.py`)

**Different method.** In coordinates $(s,t,c)$, with $\mathrm{Den}=12(1+st)(2-c-s(1-t)^2)>0$ on $F$:
$$\Phi:=\kappa\,\mathrm{Den}-\mathrm{Num}=\alpha(s,t)+\beta(s,t)\,c+3c^2\quad(\text{convex in }c),$$
$$\alpha=a(t)s^2+b(t)s+24\kappa,\qquad a=(1-t)^2(t^2+2t+3-12\kappa t),\qquad b=4\big(t^3-1-3\kappa(t^2-4t+1)\big),$$
$$\beta=6s-4-4st-12\kappa(1+st),\qquad D(t):=96\kappa a-b^2=-144\kappa^2(1+t^2)^2+96\kappa(t^5-3t^4+t^3-t^2+2)-16(1-t^3)^2 .$$

- **Part A** ($st\ge8$). The analytic bound F(ii), re-derived above.
- **Part B** (face $c=0$, a 1-D problem). $a>0$ on $[0,1)$ because $12\kappa<2$, and $\alpha(s,1)=24\kappa(1+s)>0$.
  - *Exact, in $\mathbb Q(t^*)$:* $D(t^*)=D'(t^*)=0$. Here $\kappa=\kappa(t^*)$ is the exact value of $J(\sigma(t^*),t^*,0)$,
    which is also checked exactly.
  - *Interval:* $D''>0$ on $I^*=[0.212,0.234]\ni t^*$. Outside $I^*$, on 15 intervals, either $b>0$ (then
    $\alpha\ge24\kappa$ for $s\ge0$) or $D>0$ (the smallest certified lower bound is $3.0\cdot10^{-4}$).
  - Hence $\alpha\ge0$, with equality only at $(s^*,t^*)$.
- **Part C** ($c>0$, a 2-D problem). The search runs over $(s,t)\in[0,16]\times[0,1]$, and each box satisfies one of:
  - $\beta>0$: then $\Phi>\alpha\ge0$. This holds on 65 boxes.
  - $12\alpha-\beta^2>0$: then $\Phi>0$ for every real $c$. This holds on 127 boxes, with smallest bound $7.7\cdot10^{-6}$.

  In addition, 11 boxes have an empty fibre in $c$ (they are infeasible). The maximum depth is 22. There is no degenerate
  point, because $\beta(p^*)=0.0273>0$.
- **Arithmetic.** Exact rationals throughout, with Taylor forms at box centres. $\kappa$ is in an interval of width
  $8\cdot10^{-50}$, obtained by 160 exact bisections of $p_6$ and the monotonicity of $\kappa(T)$.
- **Why so few boxes** (about 200, against $1.1\cdot10^5$ for the constructor). Eliminating $c$ by convexity removes the
  direction in which $\kappa-J\approx1.35\cdot10^{-3}c$ is degenerate. The double root at $t^*$ is then handled exactly
  in one variable.
- **Mutation tests** (all behave as they should):
  - The Taylor bounds enclosed every dense sample: 0 violations in 300 random boxes $\times$ 162 samples.
  - With $D-10^{-3}$, Part B fails.
  - With $\beta-0.05$, Part C fails near $p^*$.
  - With $\beta-0.02$, Part C fails at $s\approx0$, $t\approx1$. There the mutated claim really is false:
    $24\kappa-(12\kappa+4.02)^2/12<0$.

**Conclusion:** $J\le\kappa$ on $F$, with equality only at $(s^*,t^*,0)$. **Lemma F is confirmed.**

---------------------------------------------------------------------------------------------------------------------

## 6. Algebra (`audit_code/algebra_check.py`, log `algebra_check.out`)

- $p_6$ is irreducible. Its real roots are $-1.43120927\ldots$ and $t^*=0.22282105163041863839\ldots$; it has exactly one
  root in $(0,1)$, since $p_6'>0$ there.
- *Critical equations, own derivation.* The numerators factor as $-12(t-1)E_s$ and $12sE_t$, and
  $\mathrm{Res}_s=576t^2(t-1)^2(t+1)(2t+1)(t^2+1)^4p_6$, as claimed.
- *Common root.* Euclid's algorithm in $\mathbb Q(T)[s]$ gives $s^*=\sigma(t^*)$, exactly the constructor's $\sigma$.
- *Uniqueness of the critical point.* The other root of $E_s(\cdot,t^*)$ is $8.6933$, where $E_t=-158.1\ne0$. So the
  interior critical point on the face $c=0$ is unique.
- **$\kappa=\frac{t^{*5}}{30}+\frac{t^{*4}}{20}+\frac{t^{*3}}{30}+\frac{t^{*2}}{60}+\frac{t^*}{10}+\frac1{15}=0.09028658295807028088901409104795734879911697899624\ldots$**
  - Minimal polynomial (by linear algebra on $1,T,\dots,T^5$): exactly $360k^6+1992k^5+3876k^4-1890k^3+129k^2+34k-3$.
  - The sextic is irreducible. Its real roots are $-0.1304149646\ldots$ and $\kappa$, so $\kappa$ is the unique positive root.
- The minimal polynomials of $s^*$ and $a^*=1-s^*(1-t^*)$ are as claimed in §5 of the constructor's file.
- **Galois group $S_6$** (not used in any proof). Argument by Dedekind's theorem:
  - the discriminant $2^{12}3^5 31^4 160621^3$ is not a square;
  - the sextic is irreducible, so the group is transitive;
  - the type $(5,1)$ mod 23 gives a 5-cycle, so the group is 2-transitive;
  - the type $(3,2,1)$ mod 13 is an element whose cube is a transposition;
  - a 2-transitive group containing a transposition is $S_6$.

  So $\kappa$ has no expression in radicals.

---------------------------------------------------------------------------------------------------------------------

## 7. Sharpness and non-attainment (`audit_code/sharpness_check.py`, log `sharpness_check.out`)

- **Pentagons $P_\ell$ of §6.3.** For rational $(s,t)\approx(s^*,t^*)$, exact checks show each is strictly convex, has
  $x$-range $[-1,0]$, $E$ of length $\ell$, and lies in the strip of slope $s\ell$. So each is in $\mathcal Q$. The values
  are $\kappa-0.09875/\ell$, matching `approach_rate.out`.
- **Hexagon plus apex** (the paper's class). Each was checked exactly with the K1 checker for $\ell=10^e$,
  $e\in\{2,3,4,6,8\}$, and $\delta=1/\ell$, at two rational approximations of $(s^*,t^*)$. Every one satisfies:
  - no vertical side, a single leftmost point, and $\omega=1$;
  - $E_0$ is a longest chord, and parallel support lines exist;
  - $\Omega_0$ equals the hexagon;
  - $c_p-c_a<\kappa$ (certified), with $\kappa-(c_p-c_a)\approx0.144/\ell\to0$ (for example $1.44\cdot10^{-9}$ at $\ell=10^8$).
- **Non-attainment.** Re-checked. Equality in F forces $n^*=s^*\delta_{1-t^*}$. Equality in R3 forces $n'=n^*$. R2 then
  forces $h=s^*\mathbf 1_{[-t^*,0)}$ a.e., which contradicts $h>0$ from R1. Valid for every $Q\in\mathcal Q$, including
  non-polygons.

## 8. Numerical attacks that bypass the reduction (evidence only)

| search | result |
|---|---|
| 20000 random admissible $Q$, value computed from the vertices | $\max=0.089313<\kappa$ |
| local search seeded at and around the optimum: polygons with $N=2..5$ pieces, finite $\ell\le10^6$, free strip slope, value from vertices (`local_attack.out`) | best $\kappa-7.2\cdot10^{-8}$; never above $\kappa$ |
| the class $\mathcal C$ directly: step functions with $K=2..4$ free breakpoints | best $=\kappa$ to 32 digits, at the claimed extremal $(w,h)$; never above |
| crude global searches from random starts (`numerics_part2/3.out`) | weak; stayed below $\kappa$ (0.08998, 0.08920) |

---------------------------------------------------------------------------------------------------------------------

## 9. Remarks (do not block validity; no fixes required)

1. **K1 wording.** The headline (line 38) says "its longest vertical chord is $E_0$". It should read "*a* longest
   vertical chord", since $\ell\equiv100$ on $[-\frac15,0]$. The constructor already says this in §2 (line 123), and it
   is allowed by the paper. Example 1′ (verified here) gives a unique longest chord if a referee prefers one.
2. **The "Markov–Krein" label for R3 is not load-bearing.** The proof given (comparison polynomial
   $(r-r_0)^2(r-1)$) is complete and self-contained.
3. **Ledger row A0 overstates the class.** It says "(**) concerns exactly $\mathcal Q$". In fact the paper's class
   $\{\Omega_0\}$ is a proper subset of $\mathcal Q$: $\mathcal Q$ also contains non-polygons and sets with a vertical
   left side. What is proved, and all that K2 needs, is that the two suprema coincide (Lemma 0(d) and §1 above). The
   accompanying remarks on which lemmas Part 1 of the paper uses are not needed.
4. **T′ ("horizontal strip, $h\equiv0$") is a wide-limit statement.** At finite $\ell$, a horizontal strip has
   $0<h\le\varepsilon$. The ledger already says "wide-limit". T′ is not part of K1 or K2.
5. **`code/polygon_search.py` evaluates values through the identity of Lemma R1**, not from the vertices. The audit's
   searches (§8) evaluate from the vertices, so they are independent of R1.

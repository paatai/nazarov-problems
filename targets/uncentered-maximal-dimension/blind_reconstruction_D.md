# Blind reconstruction D — uncentered-maximal-dimension (N029), fourth pass

**Level 1** (statements R1–R4 of `blind_statements_D.md` only).

Files read: `targets/ROLES.md`, `blind_statements_D.md`, `NOTE.md`, and `AUDIT.md` lines 1–114 (up to and including "Coordinator's verdict,
third pass"). I also read the first 25 lines of `blind_reconstruction_C.md`, for the report format only. A heading search of `AUDIT.md`
displayed the one-line heading of the fourth-pass section (name, date, line count, "UNAUDITED"); nothing below that heading was read.

Files not read: `constructor_D.md`, `code_D/`, `audit_hostile_D.md`, any fourth-pass audit, the paper audits `AUDIT_paper_*_v3.md`,
`paper/.../STATUS.md`, `constructor_A.md`–`constructor_C.md` and their audits, and `main.tex`.

Literature checked: the abstract of Bourgain's IHES preprint M/84/58 (the preprint of Amer. J. Math. 108 (1986) 1467–1476); Deleaval–Guédon–Maurey,
*Dimension free bounds for the Hardy–Littlewood maximal operator associated to convex sets*, Ann. Fac. Sci. Toulouse Math., DOI 10.5802/afst.1567 (formula
(0.3.M), §5 and Theorem 5.1); Bourgain–Mirek–Stein–Wróbel, arXiv:1812.00153, §1.1.

The access rules forbid reading the written proof, so I could not compare with it. That comparison is left to the coordinator.

## Verdict

| | status | extra hypothesis |
|---|---|---|
| R1 ($\int\rho_U^q\le A^q\lvert U\rvert$; $\int_U(\rho_U-\Lambda)_+\le A^q\lvert U\rvert/\Lambda^{q-1}$) | **proved** | none |
| R2 (gain for every $p$; dimension-free via Bourgain) | **proved**, with the constant 16 improved to 1; $c_0=\frac14$ works | none; Bourgain's theorem is used within its exact hypotheses (§4.2) |
| R3 ($L^s$ version) | **proved** with $C=2$ (so also with $C=4$) | none |
| R4 (slab formula; $\rho_U$ unbounded) | **proved** | none |

No statement is false. Each proof is short and uses only:

- the verified third-pass facts about $\rho_U$ (re-derived in §0 for completeness);
- the inequality $\langle f\rangle_{S(c)}\le\lambda$ for centres $c$ in $\{M_1f>\lambda\}$;
- Hölder duality;
- the layer-cake formula.

The key point is that the exponent $s$ at which $M_0^K$ is bounded is decoupled from $p$. The argument uses $A_{K,s}$ only through the bound
$\|\rho_U\|_{s'}\le A_{K,s}|U|^{1/s'}$ of R1. Bourgain's $L^2$ theorem ($s=2$) therefore gives a dimension-free gain for **every**
$p\in(1,\infty)$, even though dimension-free $L^p$ bounds for general bodies are known only for $p>3/2$.

---

## 0. Conventions and the facts used

$K$ is a centrally symmetric convex body: compact, convex, with nonempty interior, and $K=-K$. Hence $0\in\operatorname{int}K$, and
$\|x\|_K=\inf\{t>0:x\in tK\}$ is a norm with $K=\{\|x\|_K\le1\}$ and $\operatorname{int}K=\{\|x\|_K<1\}$. We have $|c+rK|=r^n|K|$ and $|\partial K|=0$,
since $\partial K=\{\|x\|_K=1\}\subset(1+\varepsilon)K\setminus(1-2\varepsilon)K$ for $0<\varepsilon<\frac12$, which has measure
$((1+\varepsilon)^n-(1-2\varepsilon)^n)|K|\to0$. The family is
$\mathcal K=\{c+rK:c\in\mathbb R^n,\ r>0\}$ (closed bodies), and $\langle g\rangle_S=|S|^{-1}\int_Sg$.

**(P1) The distance function.** Let $U\subsetneq\mathbb R^n$ be open with $|U|<\infty$, and put $\delta(c)=\operatorname{dist}_K(c,\mathbb R^n\setminus U)$ for every
$c\in\mathbb R^n$.

- **Lipschitz.** By the triangle inequality and symmetry, $|\delta(c)-\delta(c')|\le\|c-c'\|_K$.
- **Positivity.** $\delta>0$ exactly on $U$, because $U^c$ is closed.
- **Attainment.** The infimum is attained, because $U^c$ is closed and nonempty and the sets $\{z:\|z-c\|_K\le M\}$ are compact.
- **Interior.** For $c\in U$ we have $c+\delta(c)\operatorname{int}K\subset U$. Hence $\delta(c)^n|K|\le|U|$, so $\delta\le D:=(|U|/|K|)^{1/n}$ everywhere.
- **The body $S(c)$.** $S(c):=c+\delta(c)K\in\mathcal K$ satisfies $S(c)\subset\bar U$. It contains a nearest point $z_c\in U^c$, and
  $S(c)\cap U^c\subset\partial S(c)$, which is a null set.

**(P2) Identity, total mass, support.** The integrand $H(c,y)=1_U(c)\,1\{\|y-c\|_K\le\delta(c)\}\,(|K|\delta(c)^n)^{-1}$ is Borel on
$\mathbb R^n\times\mathbb R^n$, since $\delta$ is continuous. By Tonelli, $\rho_U(y)=\int H(c,y)\,dc\in[0,\infty]$ is Borel and

$$\int g\,\rho_U=\int_U\langle g\rangle_{S(c)}\,dc\qquad\text{for every measurable }g\ge0. \tag{F1}$$

For Lebesgue measurable $g$, replace $g$ by a Borel $\tilde g=g$ a.e.; neither side changes. Two special cases:

- $g=1$ gives $\int\rho_U=|U|$ (F2).
- $g=1_{U^c}$ gives $\int_{U^c}\rho_U=\int_U|S(c)\cap U^c|/|S(c)|\,dc=0$, so **$\rho_U=0$ a.e. outside $U$** (F5).

**(P3) Pointwise lower bound (verified third pass; re-derived).** For every $y\in U$, $\rho_U(y)\ge\kappa_n=\int_0^1\frac{nu^{n-1}}{1+u}du>\frac12$.

*Proof.* Set $\varphi(c)=\delta(c)-\|c-y\|_K$; it is continuous. If $\varphi(c)\ge0$ then $\delta(c)>0$ (if $c\ne y$ because $\|c-y\|_K>0$; if $c=y$ because
$y\in U$). Hence $\{\varphi\ge0\}=\{c\in U:y\in S(c)\}$ and $\rho_U(y)=\int_{\{\varphi\ge0\}}dc/(|K|\delta(c)^n)$.

Fix $\theta\in\partial K$. The function $t\mapsto\varphi(y+t\theta)=\delta(y+t\theta)-t$ is non-increasing, because $\delta(y+t'\theta)\le\delta(y+t\theta)+(t'-t)$
for $t<t'$. It equals $\delta(y)>0$ at $t=0$ and is at most $D-t$. So $T=T(\theta):=\max\{t:\varphi(y+t\theta)\ge0\}\in(0,D]$ exists, and
$\{t\ge0:\varphi(y+t\theta)\ge0\}=[0,T]$. By maximality and continuity, $\varphi(y+T\theta)=0$, i.e. $\delta(y+T\theta)=T$. Therefore, for $0<t\le T$,

$$\delta(y+t\theta)\le\delta(y+T\theta)+(T-t)=2T-t.$$

We now use polar coordinates for the norm: $dc=n|K|t^{n-1}dt\,d\sigma_K(\theta)$, where $\sigma_K$ is the cone probability measure on $\partial K$. The
integrand is Borel in $(t,\theta)$, so Tonelli applies and

$$\rho_U(y)\ge\int_{\partial K}\int_0^{T(\theta)}\frac{nt^{n-1}}{(2T(\theta)-t)^n}\,dt\,d\sigma_K(\theta)=\int_0^1\frac{nu^{n-1}}{(2-u)^n}du=\int_0^1\frac{nv^{n-1}}{1+v}dv=\kappa_n,$$

using the substitutions $t=Tu$ and $u=2v/(1+v)$. Finally $\kappa_n>\frac12$ because $\frac1{1+u}>\frac12$ on $[0,1)$. $\square$

**(P4) The level sets of $M_1$.** Let $1<p<\infty$, $0\le f\in L^p$, $\lambda>0$ and $U_\lambda=\{M_1f>\lambda\}$.

- (a) *$U_\lambda$ is open.* Suppose $x\in S=c+rK$ with $\langle f\rangle_S>\lambda$. Since $\int_{c+r'K}f\downarrow\int_{c+rK}f$ as $r'\downarrow r$, some $r'>r$ still has
  $\langle f\rangle_{c+r'K}>\lambda$. This body contains the neighbourhood $x+(r'-r)K$ of $x$. In particular $M_1f$ is lower semicontinuous.
- (b) *$M_1f\ge f$ a.e.* The family $\{x+rK\}$ is comparable to balls: $x+rK\subset B(x,rR_K)$ and $|x+rK|=c_K|B(x,rR_K)|$. So at every Lebesgue point
  $\langle f\rangle_{x+rK}\to f(x)$, and $x+rK\ni x$.
- (c) *$M_1f\le2^nM_0^Kf$.* If $x\in c+rK$ then $c+rK\subset x+2rK$, by symmetry and the triangle inequality. Hence
  $\|M_1f\|_p\le2^nA_{K,p}\|f\|_p<\infty$. Here $A_{K,p}<\infty$ for fixed $n,K$ is classical (Vitali covering and Marcinkiewicz interpolation). It follows
  that $|U_\lambda|\le\lambda^{-p}\|M_1f\|_p^p<\infty$ and $U_\lambda\ne\mathbb R^n$.
- (d) *Key property.* With $S(c)$ built from $U=U_\lambda$: **for every $c\in U_\lambda$, $\langle f\rangle_{S(c)}\le\lambda$.** Indeed $z_c\in S(c)\setminus U_\lambda$ and
  $S(c)\in\mathcal K$, so $\langle f\rangle_{S(c)}\le M_1f(z_c)\le\lambda$.

## 1. R1 — proved

*Hypothesis.* $1<q<\infty$ and $\|M_0^Kg\|_{q'}\le A\|g\|_{q'}$ for all $g\in L^{q'}$.

**Step 1.** For $g\in L^{q'}$, the map $c\mapsto\langle|g|\rangle_{c+rK}$ is continuous for each $r$ (dominated convergence, using $|\partial K|=0$). So $M_0^Kg$
is lower semicontinuous and hence Borel. By (F1), using $\langle|g|\rangle_{S(c)}=\langle|g|\rangle_{c+\delta(c)K}\le M_0^Kg(c)$ and then Hölder on $U$:

$$\int|g|\rho_U=\int_U\langle|g|\rangle_{S(c)}dc\le\int_UM_0^Kg\le|U|^{1/q}\|M_0^Kg\|_{q'}\le A|U|^{1/q}\|g\|_{q'}.$$

**Step 2 (duality, with no a priori integrability of $\rho_U$).** Let $\rho_N=\min(\rho_U,N)$. By (F5), $\rho_N$ vanishes a.e. off $U$, so
$\int\rho_N^q\le N^q|U|<\infty$. If $\int\rho_N^q>0$, put $g=\rho_N^{q-1}$. Then $\|g\|_{q'}=(\int\rho_N^q)^{1/q'}$, and Step 1 gives

$$\int\rho_N^q\le\int\rho_U\rho_N^{q-1}\le A|U|^{1/q}\Big(\int\rho_N^q\Big)^{1/q'}.$$

Hence $\int\rho_N^q\le A^q|U|$. Monotone convergence as $N\to\infty$ gives **$\int\rho_U^q\le A^q|U|$**. In particular $\rho_U<\infty$ a.e.

**Step 3.** Pointwise, $(\rho-\Lambda)_+\le\rho^q\Lambda^{1-q}$: the left side is $0$ if $\rho\le\Lambda$, and if $\rho>\Lambda$ then
$\rho-\Lambda<\rho\le\rho(\rho/\Lambda)^{q-1}$. Integrating over $U$:

$$\int_U(\rho_U-\Lambda)_+\le\Lambda^{1-q}\int\rho_U^q\le A^q|U|/\Lambda^{q-1}.\qquad\square$$

*Remark.* R1 yields lower bounds for $A_{K,q'}$. For example, the R4 slab with $R\to\infty$ and $\int_0^1(\frac12\log\frac1{y(1-y)})^2dy=2-\frac{\pi^2}{12}$ give
$A_{[-1,1]^n,2}^2\ge2-\pi^2/12\approx1.178$ in every dimension. This is consistent with what is known: in dimension 1, $A\ge\sqrt{1.5}$ already from
$f=1_{[0,1]}$, and Bourgain's 2014 cube theorem gives only upper bounds.

## 2. The level-set lemma (used for R2 and R3)

**Lemma L.** Let $1<p<\infty$, $1<s<\infty$, $0\le f\in L^p$, $\lambda>0$ and $U=U_\lambda$. Then

$$\kappa_n\!\int(f-\lambda)_+\ \le\ \int_U(f-\lambda)_+\rho_U\ \le\ \int_U(\lambda-f)_+\rho_U\ \le\ A_{K,s}\,|U|^{1/s'}\Big(\int_U(\lambda-f)_+^s\Big)^{1/s}.$$

*Proof.* If $U=\emptyset$, then $f\le\lambda$ a.e. by (P4b), and every term is $0$. Otherwise $U$ is open and nonempty, with $|U|<\infty$ and
$U\ne\mathbb R^n$ (P4a, P4c), so (P1)–(P3) apply.

1. *First inequality.* By (P4b), $(f-\lambda)_+=0$ a.e. off $U$, and on $U$ we have $\rho_U\ge\kappa_n$ (P3).
2. *Second inequality.* For $c\in U$, (P4d) gives $\int_{S(c)}(f-\lambda)\le0$, with $\int_{S(c)}f<\infty$ because $S(c)$ is bounded. So
   $\langle(f-\lambda)_+\rangle_{S(c)}\le\langle(\lambda-f)_+\rangle_{S(c)}$. Integrate over $c\in U$ and apply (F1) to both functions. By (F5), both sides may be
   written as integrals over $U$. The right side is at most $\lambda\int\rho_U=\lambda|U|<\infty$, so no $\infty-\infty$ occurs.
3. *Third inequality.* Apply Hölder with exponents $(s',s)$, then R1 with $q=s'$, $q'=s$, $A=A_{K,s}$: $\|\rho_U\|_{s'}\le A_{K,s}|U|^{1/s'}$. $\square$

## 3. R3 — proved, with $C=2$

**Theorem.** Let $1<p,s<\infty$ and $0\le f\in L^p$ with $f\ne0$, and put $X=\|M_1f\|_p^p/\|f\|_p^p$. Then

$$X^{s-1}(X-1)\ge t_s:=\Big(\frac{\kappa_n}{(p-1)A_{K,s}}\Big)^s,\qquad\text{hence}\qquad X\ge1+\frac{t_s}{t_s+2^{s-1}}\ge1+\frac{\kappa_n^s}{\kappa_n^s+(2(p-1)A_{K,s})^s}.$$

*Proof.* Multiply Lemma L by $\lambda^{p-2}$ and integrate over $\lambda\in(0,\infty)$. Fix Borel representatives. The functions $(x,\lambda)\mapsto(f(x)-\lambda)_\pm$
and $1\{M_1f(x)>\lambda\}$ are then Borel ($M_1f$ is lower semicontinuous), and everything is nonnegative, so Tonelli applies throughout.

*Left side.* For $a\ge0$, $\int_0^a\lambda^{p-2}(a-\lambda)d\lambda=\frac{a^p}{p-1}-\frac{a^p}p=\frac{a^p}{p(p-1)}$; $p>1$ makes $\lambda^{p-2}$ integrable at $0$.
So the left side is $\kappa_n\|f\|_p^p/(p(p-1))$.

*Right side.* Let $V(\lambda)=|U_\lambda|$ and $J(\lambda)=\int_{U_\lambda}(\lambda-f)_+^s$. Writing $\lambda^{p-2}=\lambda^{(p-1)/s'}\lambda^{(p-1-s)/s}$, Hölder in $\lambda$
gives

$$\int_0^\infty\lambda^{p-2}V^{1/s'}J^{1/s}d\lambda\le\Big(\int_0^\infty\lambda^{p-1}V\Big)^{1/s'}\Big(\int_0^\infty\lambda^{p-1-s}J\Big)^{1/s}.$$

We bound the two factors separately.

- By the layer-cake formula, $\int_0^\infty\lambda^{p-1}V\,d\lambda=\|M_1f\|_p^p/p$.
- By Tonelli, $\int_0^\infty\lambda^{p-1-s}J\,d\lambda=\int\!\big(\int_{f(x)}^{M_1f(x)}\lambda^{p-1-s}(\lambda-f(x))^s\,d\lambda\big)dx$; the integrand vanishes
  unless $f(x)<\lambda<M_1f(x)$. Since $(\lambda-a)^s\le\lambda^s$ for $0\le a\le\lambda$, the inner integral is at most $(m^p-a^p)/p$, where $m=M_1f(x)$ and
  $a=f(x)$. As $M_1f\ge f$ a.e. and both lie in $L^p$, this factor is at most $(\|M_1f\|_p^p-\|f\|_p^p)/p$.

Combining,

$$\frac{\kappa_n\|f\|_p^p}{p(p-1)}\le\frac{A_{K,s}}p\,\|M_1f\|_p^{p/s'}\big(\|M_1f\|_p^p-\|f\|_p^p\big)^{1/s}.$$

Dividing by $\|f\|_p^p/p$ and raising to the power $s$ gives $X^{s-1}(X-1)\ge t_s$, using $s/s'=s-1$.

*Algebra.* We know $X\ge1$.

- If $X\ge2$, then $X-1\ge1>t_s/(t_s+2^{s-1})$.
- If $1\le X<2$, then $X^{s-1}<2^{s-1}$, so $X-1\ge t_sX^{1-s}>t_s2^{1-s}\ge t_s/(t_s+2^{s-1})$.

Finally, $\frac{t_s}{t_s+2^{s-1}}=\frac{\kappa_n^s}{\kappa_n^s+2^{s-1}((p-1)A_{K,s})^s}\ge\frac{\kappa_n^s}{\kappa_n^s+(2(p-1)A_{K,s})^s}$. Since the bound decreases in $C$,
it holds with $C=2$ and hence with the write-up's $C=4$. For general (signed) $f\in L^p$, use $M_1f=M_1|f|$. $\square$

## 4. R2 — proved (sharper constant), and the dimension-free consequence

### 4.1 The gain

Take $s=2$, so $A_{K,2}=A_K$. Section 3 gives $X(X-1)\ge t:=\kappa_n^2/((p-1)^2A_K^2)$. This implies $X\ge1+\frac t{1+t}$: if $X<1+\frac t{1+t}$, then
$X(X-1)<\frac{t(1+2t)}{(1+t)^2}\le t$, since $1+2t\le(1+t)^2$. Hence, for every $n$, every symmetric convex body $K$, every $p\in(1,\infty)$ and every
$0\le f\in L^p$:

$$\|M_1f\|_p^p\ \ge\ \Big(1+\frac{\kappa_n^2}{\kappa_n^2+(p-1)^2A_K^2}\Big)\|f\|_p^p.$$

This implies the write-up's version, which has $16(p-1)^2A_K^2$ in the denominator. Since $\kappa_n>\frac12$ and $x\mapsto x^2/(x^2+b)$ is increasing,
the right side is at least $1+\frac1{1+4(p-1)^2A_K^2}\ge1+\frac{1/4}{1+(p-1)^2A_K^2}$. So **$c_0=\frac14$** works, and it is absolute.

### 4.2 Bourgain's theorem: exact statement and how it is used

**Bourgain, Amer. J. Math. 108 (1986) 1467–1476** (IHES preprint M/84/58, abstract). For a centrally symmetric convex body $B\subset\mathbb R^n$ let
$M_Bf(x)=\sup_{r>0}|rB|^{-1}\int_{rB}|f(x+y)|\,dy$. There is a numerical constant $D$, *independent of $B$ and of the dimension $n$*, such that
$\|M_Bf\|_{L^2(\mathbb R^n)}\le D\|f\|_{L^2(\mathbb R^n)}$.

Deleaval–Guédon–Maurey (Theorem 5.1, with $M_C$ defined in their (0.3.M) as the centred average of $|f|$) state the same thing: "there exists a universal
constant $\kappa_2$ such that for every integer $n\ge1$ and every symmetric convex body $C\subset\mathbb R^n$, $\|M_Cf\|_2\le\kappa_2\|f\|_2$." Bourgain–Mirek–Stein–Wróbel
(§1.1) also state it this way.

*Normalization.* Bourgain's proof places $B$ in an isotropic position of volume 1. This costs nothing, because for $T\in GL(n)$ we have
$M_{TB}f=(M_B(f\circ T))\circ T^{-1}$, so $\|M_{TB}\|_{L^p\to L^p}=\|M_B\|_{L^p\to L^p}$. Deleaval–Guédon–Maurey make this reduction explicit in §5.

*Matching definitions.* With $B=K$ ($K=-K$), $M_B=M_0^K$. Hence **$A_K\le A_0:=D$ for all $n$ and all symmetric convex bodies $K$**, and the hypotheses are
exactly those of the setting.

### 4.3 Consequence

For every $n$, every symmetric convex body $K$ and every $1<p<\infty$:

$$c_K(n,p,1)\ge1+\frac{1}{1+4(p-1)^2A_0^2},\qquad \varepsilon^*_K(n,p,1)=c_K(n,p,1)^{1/p}-1\ge\Big(1+\frac1{1+4(p-1)^2A_0^2}\Big)^{1/p}-1=:e(p)>0.$$

The bound $e(p)$ depends only on $p$. The definition of $c_K$ over $0\le f\in C_c$ is covered, since the inequality holds on all of $L^p$. So Question (a)
(NOTE.md §2: exponential decay, polynomial decay, or a positive $n$-independent lower bound?) has the answer **positive $n$-independent lower bound**, for
every $p>1$ and every symmetric convex body, including cubes and balls. Combined with the verified cube upper bound
$\varepsilon^*_{\rm cube}\le(p/(p-1))^{1/p}-1$, this gives $\varepsilon^*_{\rm cube}(n,p,1)\asymp_p1$.

Remarks:

- **Behaviour in $p$ (not claimed sharp).** As $p\to\infty$, $e(p)\sim(4A_0^2p^3)^{-1}$, whereas the cube upper bound is of order $p^{-2}$.
- **Combining with the third pass.** As $p\to1^+$ the bound tends to $2$, while the verified third-pass bound $\kappa_np/(p-1)$ tends to $\infty$. Both hold,
  so $c_K\ge\max\{\kappa_np/(p-1),\,1+\kappa_n^2/(\kappa_n^2+(p-1)^2A_K^2)\}$.
- **Uncentered operator only.** Nothing here concerns $M_\lambda$ with $\lambda<1$ (Question (b)); for the ball with $\lambda=0$ the gain is false when
  $p>n/(n-2)$ (NOTE.md §3).

## 5. R4 — proved

Let $K=[-1,1]^n$, so $\|x\|_K=|x|_\infty$, and $U=(0,1)\times(-R,R)^{n-1}$ with $R\ge1$. Then $U$ is open, $|U|=(2R)^{n-1}$ and $U\ne\mathbb R^n$. The
complement of $U$ is the union of the half-spaces $\{x_1\le0\}$, $\{x_1\ge1\}$ and $\{\pm x_j\ge R\}$. The $\ell^\infty$ distance from $c\in U$ to a union
is the minimum of the distances, so

$$\delta(c)=\min\big(c_1,\,1-c_1,\,\min_{j\ge2}(R-|c_j|)\big)\le h(c_1):=\min(c_1,1-c_1)\le\tfrac12 .$$

Fix $y$ with $0<y_1<1$ and $|y_j|\le R-1$ for $j\ge2$. Consider the condition

$$(*)\qquad c_1\in(0,1),\quad |c_1-y_1|\le h(c_1),\quad |c_j-y_j|\le h(c_1)\ \ \text{for all }j\ge2.$$

**Claim.** $\{c\in U:\ y\in S(c)\}=\{c:\ (*)\}$, and on this set $\delta(c)=h(c_1)$.

- *If $y\in S(c)$:* then $|y-c|_\infty\le\delta(c)\le h(c_1)$, which is $(*)$.
- *If $(*)$ holds:* then $|c_j|\le|y_j|+h(c_1)\le R-\frac12$, so $R-|c_j|\ge\frac12\ge h(c_1)$. Hence $c\in U$ and $\delta(c)=h(c_1)$, so
  $|y-c|_\infty\le\delta(c)$, i.e. $y\in S(c)$.

Now use $|S(c)|=(2\delta(c))^n$ and integrate first over $c_2,\dots,c_n$, a cube of side $2h(c_1)$, by Tonelli:

$$\rho_U(y)=\int_0^1 1\{|c_1-y_1|\le h(c_1)\}\frac{(2h(c_1))^{n-1}}{(2h(c_1))^n}dc_1=\int_0^1\frac{1\{|c_1-y_1|\le h(c_1)\}}{2h(c_1)}dc_1 .$$

Split at $c_1=\frac12$:

- For $c_1\le\frac12$: $h=c_1$, and the condition reads $c_1\ge y_1/2$ (the other half holds because $y_1>0$). The contribution is
  $\int_{y_1/2}^{1/2}\frac{dc_1}{2c_1}=\frac12\log\frac1{y_1}$.
- For $c_1>\frac12$: $h=1-c_1$, and the condition reads $c_1\le\frac{1+y_1}2$ (the other half holds because $y_1<1$). The contribution is
  $\int_{1/2}^{(1+y_1)/2}\frac{dc_1}{2(1-c_1)}=\frac12\log\frac1{1-y_1}$.

The sum is **$\rho_U(y)=\frac12\log\frac1{y_1(1-y_1)}$**, in every dimension. It tends to $\infty$ as $y_1\to0^+$ or $y_1\to1^-$, so $\sup_U\rho_U=\infty$
and no $L^\infty$ bound on $\rho_U$ holds. The singularity is logarithmic, so $\rho_U\in L^q$ for every $q<\infty$, consistent with R1. The minimum value
$\log2=\kappa_1>\kappa_n$ is consistent with (P3). $\square$

The restriction $|y_j|\le R-1$ is what the argument needs: at $c_1=\frac12$ we have $h=\frac12$. Just outside this region the formula fails (numerics below);
the statement does not claim it there.

## 6. Numerics (evidence only; `code_blind_D/`, single thread, each run under 15 s)

- **`check_r4_slab.py`** (output in `check_r4_slab.out`). Brute-force midpoint quadrature over centres $c$ of
  $\int_U1\{|y-c|_\infty\le\delta(c)\}(2\delta(c))^{-n}dc$, with $R=1.5$.
  - $n=2$: agreement with $\frac12\log\frac1{y_1(1-y_1)}$ to $\le6\cdot10^{-4}$ at 4 points, including $y_1=0.02$ and $|y_2|=R-1$.
  - $n=3$ (grid adapted to the box $|c_j-y_j|\le h(c_1)$): agreement to $\le5\cdot10^{-5}$ at 4 points, including $y_1=0.01$.
  - At points outside the claimed region the formula is off by 0.02–0.045 (3–6%), as expected.
- **`check_scalar_steps.py`** (output in `check_scalar_steps.out`).
  - The three expressions for $\kappa_n$ agree (ray integral, value at the centre of a body, definition), for $n\in\{1,2,3,5,10,50,200\}$; $\kappa_n>\frac12$.
  - Symbolic check (sympy): $\int_0^a\lambda^{p-2}(a-\lambda)d\lambda=a^p/(p(p-1))$.
  - At the smallest admissible $X$ (the root), $X-1\ge t/(1+t)$ for $s=2$, and $X-1\ge t/(t+2^{s-1})$ for $s\in[1.01,30]$, $t\in[10^{-8},10^{8}]$; the
    minimum slack is $\ge0$.
  - $\int_0^1(\frac12\log\frac1{y(1-y)})^2dy=2-\pi^2/12$.
- **`check_chain_1d.py`** (output in `check_chain_1d.out`). Exact one-dimensional level sets $\{M_1f>\lambda\}$ for random step functions, via
  $G(t)=\int_0^t(f-\lambda)$, with the closed-form $\rho_U$ on each component; 8 functions × 120 levels.
  - All three inequalities of Lemma L hold, with minimum slacks $3.7\cdot10^{-5}$, $8.3\cdot10^{-3}$ and $4.4\cdot10^{-2}$. The smallest slack occurs near
    the top level, where $\rho\approx\kappa_1$ at the midpoint.
  - The ratios $X$ for $p=1.5,2,4$ lie above $p/(p-1)$ (Lerner) and above the R2 bound.

## 7. Discrepancies, sharpenings and remarks

1. **R2 constant.** The write-up's $16$ can be replaced by $1$ (solve $X(X-1)\ge t$ exactly), and $c_0=\frac14$ is admissible. This is not a correctness
   issue: the stated form is weaker.
2. **R3 constant.** $C=2$ suffices, via the dichotomy $X<2$ / $X\ge2$; $C=4$ is also true.
3. **No extra hypotheses.** Central symmetry of $K$ is used in three places: the two-sided Lipschitz bound for $\delta$ along rays in (P3), the bound
   $M_1\le2^nM_0^K$ (used only to know that $\|M_1f\|_p<\infty$ and $|U_\lambda|<\infty$), and Bourgain's theorem. All are within the stated setting.
   $A_{K,s}<\infty$ for every fixed $(n,K)$ and $s>1$, so R1 and R3 are never vacuous. They are dimension-free whenever $A_{K,s}$ is. For context only
   (not used): this holds for $s=2$ for all $K$ (Bourgain 1986), for $s>3/2$ for all $K$ (Bourgain, Israel J. Math. 54 (1986); Carbery 1986), and for all
   $s>1$ for cubes (Bourgain 2014).
4. **Measure-theoretic points**, all handled above: openness of $U_\lambda$ and lower semicontinuity of $M_1f$, $M_0^Kg$; $\rho_U=0$ a.e. off $U$ even when
   $|\partial U|>0$; the duality step without assuming $\rho_U\in L^q$; Tonelli for the joint $(x,\lambda)$ integrals; finiteness of $\|M_1f\|_p$.
5. **Not reconstructed:** nothing. The only item I could not do is the comparison with the written proof, which the access rules forbid.

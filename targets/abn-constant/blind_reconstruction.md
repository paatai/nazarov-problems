# Blind reconstruction — target `abn-constant` (level 1)

**Role.** Blind reconstructor, **level 1** (only the original hypotheses and the claimed conclusion were given).

**Phase 1 (Sections 0–8) was written before any other file in `targets/abn-constant/` was opened.**
Files read during Phase 1: `targets/ROLES.md`, and from Nazarov's draft `data/pdf/arch_paper.tex`: the notation list (Fourier
normalization), Chapter 2 §2.1–2.2 (Lemma 2.1, Proposition 2.2, strong annihilation, the constants $C$, $C'$ and the identity
$C=C'+1+\sqrt{C'(C'+1)}$, Theorem 2.2 and the remark after its proof), and Chapter 4 §4.2 (his Logvinenko–Sereda argument, read
for orientation only and not used).

Tags: **[proved]** = complete proof in this file; **[numerical]** = evidence only; **[not proved]** = remark, not claimed.

---

## 0. The statement under audit (level 1)

Normalization: $\hat f(\lambda)=\int_{\mathbb R}f(x)e^{-2\pi i\lambda x}\,dx$. Plancherel gives $\|\hat f\|_2=\|f\|_2$, and inversion gives
$\hat{\hat f}(x)=f(-x)$.

For measurable $E,\Sigma\subset\mathbb R$ of finite measure, $C(E,\Sigma)\in[1,\infty]$ is the best constant in

$$\|f\|_2^2\le C\Big(\int_{\mathbb R\setminus E}|f|^2+\int_{\mathbb R\setminus\Sigma}|\hat f|^2\Big)\qquad (f\in L^2(\mathbb R)),$$

and, following Nazarov, $C'(E,\Sigma)$ is the best constant in $\int_\Sigma|\hat f|^2\le C'\int_{\mathbb R\setminus\Sigma}|\hat f|^2$ for
$f\in L^2(E)$. Throughout, $T:=|E|\,|\Sigma|$.

* **(C1)** Nazarov's conjecture "$C(E,\Sigma)\le A_\delta e^{(\pi/2+\delta)T}$ for every $\delta>0$" (remark after Theorem 2.2) is false.
* **(C2)** For $E=[-a,a]$, $\Sigma=[-b,b]$ and $T\ge 4/\pi$: $c_1e^{\pi T}/T\le C(E,\Sigma)\le c_2(1+T)e^{\pi T}$ with explicit
  absolute constants. Hence the sharp exponent for intervals is $\pi$.
* **(C3)** If one of $E,\Sigma$ is an interval and the other is an arbitrary set of finite measure, then
  $C(E,\Sigma)\le A_\delta e^{(2\pi+\delta)T}$.

## 1. Outcome of Phase 1

All three claims were reconstructed with complete proofs, each in a slightly stronger form.

| result | statement | tag |
|---|---|---|
| Theorem A | intervals, all $a,b>0$: $C'\le e^{\pi T}$ and $C\le 2e^{\pi T}+\tfrac32$; for $T\ge 4/\pi$, $C<2.03\,e^{\pi T}$ | [proved] |
| Theorem B | intervals, $T\ge4/\pi$: $C\ge \dfrac{0.2477\,e^{\pi T}}{(1+2\,\mathrm{arsinh}(\pi T/2))\sqrt{\pi T/2}}\ge\dfrac{e^{\pi T}}{18\,T}$ | [proved] |
| Corollary C | (C1) holds; for intervals $T^{-1}\log C(E,\Sigma)\to\pi$ | [proved] |
| Theorem D | $E$ an interval, $\Sigma$ arbitrary (or the reverse), $0<\delta\le1$: $C'\le\delta^{-1}e^{\frac{\pi^2}{2}(1+2\delta)T}$, hence $C\le 16.2\,e^{2\pi T}$, and $C\le(\tfrac{2\pi^2}{\delta'}+\tfrac32)\,e^{(\pi^2/2+\delta')T}$ for $0<\delta'\le\pi^2$ | [proved] |

So (C2) holds with $c_1=1/18$ and $c_2=2.03$ (the factor $1+T$ is not needed), and (C3) holds with $A_\delta=16.2$ for every
$\delta\ge0$. The exponent $2\pi$ in (C3) can even be lowered to $\pi^2/2+\delta\approx4.935+\delta$.

## 2. Preliminaries

### 2.1 Invariances [proved]

(i) For $x_0,\lambda_0\in\mathbb R$ put $g(x)=f(x-x_0)e^{2\pi i\lambda_0x}$. Then $|g|=|f(\cdot-x_0)|$ and
$|\hat g|=|\hat f(\cdot-\lambda_0)|$, so $C(E+x_0,\Sigma+\lambda_0)=C(E,\Sigma)$, and likewise for $C'$.

(ii) For $g=\hat f$ we have $\hat g(x)=f(-x)$ and $\|g\|_2=\|f\|_2$, so
$\int_{\mathbb R\setminus E}|f|^2+\int_{\mathbb R\setminus\Sigma}|\hat f|^2=\int_{\mathbb R\setminus(-E)}|\hat g|^2+\int_{\mathbb R\setminus\Sigma}|g|^2$.
Hence $C(E,\Sigma)=C(\Sigma,-E)$.

Consequently, in (C2) both intervals may be centred at $0$, and in (C3) we may assume the interval is $E=[-a,a]$.

### 2.2 $C$ versus $C'$ [proved]

Let $P$ be multiplication by $\chi_E$ and $Q$ the Fourier multiplier by $\chi_\Sigma$; both are orthogonal projections. Put
$\kappa:=\|QP\|$. For $f\in L^2(E)$ with $\|f\|=1$ we have $\int_\Sigma|\hat f|^2=\|Qf\|^2$ and
$\int_{\mathbb R\setminus\Sigma}|\hat f|^2=1-\|Qf\|^2$. Since $t\mapsto t/(1-t)$ is increasing, $C'=\kappa^2/(1-\kappa^2)$, and
$C'<\infty\iff\kappa<1$.

(a) *Lower bound.* For every $0\ne f\in L^2(E)$: $C\ge\|f\|_2^2\big/\int_{\mathbb R\setminus\Sigma}|\hat f|^2$, because the first term on
the right of the defining inequality vanishes.

(b) *Upper bound.* Let $f\in L^2(\mathbb R)$, $\|f\|=1$, $x=Pf$, $y=Qf$, $s=\|x\|^2+\|y\|^2$. Then $s=\langle x+y,f\rangle\le\|x+y\|$ and
$|\langle x,y\rangle|=|\langle QPx,y\rangle|\le\kappa\|x\|\|y\|\le\kappa s/2$. So $s^2\le\|x+y\|^2\le s+\kappa s$, i.e. $s\le1+\kappa$.
Since $\|f-Pf\|^2+\|f-Qf\|^2=2-s\ge1-\kappa$,

$$C\le\frac1{1-\kappa}=\frac{1+\kappa}{1-\kappa^2}=(1+\kappa)(1+C')=1+C'+\sqrt{C'(1+C')}\le 2C'+\tfrac32 .$$

This is Nazarov's identity from §2.2. Only the inequality "$\le$" is needed, and it is proved above.

### 2.3 Classical facts used, with their hypotheses

* **(F1) Paley–Wiener / Hardy space.** If $\phi\in L^2(0,\infty)$, then $G(z)=\int_0^\infty\phi(s)e^{2\pi i zs}ds$ lies in
  $H^2(\mathbb C_+)$: it is holomorphic and $\sup_{y>0}\int|G(x+iy)|^2dx<\infty$. If $G\in H^2(\mathbb C_+)$ and $B$ is bounded and
  holomorphic on $\mathbb C_+$, then $GB\in H^2(\mathbb C_+)$.
* **(F2) Cauchy formula in $H^2$.** If $G\in H^2(\mathbb C_+)$ has boundary function $g\in L^2(\mathbb R)$ (the a.e. nontangential and
  $L^2$ limit, which equals the continuous extension when one exists), then $\frac1{2\pi i}\int\frac{g(t)}{t-z}dt$ equals $G(z)$
  for $\Im z>0$ and $0$ for $\Im z<0$ (e.g. Garnett, *Bounded Analytic Functions*, Ch. II). Applying this to
  $\overline{G(\bar z)}$ gives the mirror statement: for $G\in H^2(\mathbb C_-)$ with boundary function $g$, the same integral equals
  $-G(z)$ for $\Im z<0$ and $0$ for $\Im z>0$.
* **(F3) Hilbert transform.** $H\phi(x)=\frac1\pi\,\mathrm{p.v.}\!\int\frac{\phi(t)}{x-t}dt$ is unitary on $L^2(\mathbb R)$ (multiplier
  $-i\,\mathrm{sgn}\,\xi$). If $\phi\in L^2$ vanishes on an open interval $I$, then for $x\in I$ the integral converges absolutely and
  equals $H\phi(x)$ a.e. on $I$.
* **(F4) Extended maximum principle** (Ransford, *Potential Theory in the Complex Plane*, Thm 3.6.9). Let $D\subset\mathbb C$ be a
  domain whose boundary $\partial_\infty D$ in the Riemann sphere is non-polar, and let $u$ be subharmonic on $D$ and bounded above.
  If $\limsup_{z\to\zeta}u(z)\le0$ for every $\zeta\in\partial_\infty D$ outside a polar set, then $u\le0$ on $D$. Single points are
  polar; sets of positive length are not.
* **(F5) Definition of subharmonic** (Ransford, Def. 2.2.1): upper semicontinuous and satisfying the *local* sub-mean-value
  inequality at every point. $\log|F|$ is subharmonic for holomorphic $F$, and sums of subharmonic functions are subharmonic.
* **(F6)** Outer regularity of Lebesgue measure; Chebyshev's inequality.

## 3. Theorem A: upper bound for intervals [proved]

**Theorem A.** Let $E=[-a,a]$, $\Sigma=[-b,b]$ with $a,b>0$, so $T=4ab$. For every $f\in L^2(E)$,

$$\int_{-b}^{b}|\hat f|^2\le e^{\pi T}\int_{|\lambda|>b}|\hat f|^2 .$$

Hence $C'\le e^{\pi T}$ and $C\le1+e^{\pi T}+\sqrt{e^{\pi T}(1+e^{\pi T})}\le 2e^{\pi T}+\tfrac32$. For $T\ge4/\pi$ this gives
$C\le(2+\tfrac32e^{-4})e^{\pi T}<2.03\,e^{\pi T}\le2.03\,(1+T)e^{\pi T}$.

*Proof.* Put $\sigma=2\pi a$ and $F(z)=\hat f(z)=\int_{-a}^{a}f(x)e^{-2\pi izx}dx$, which is entire.

*Step 1 (the weight).* Let $\Omega=\mathbb C\setminus\big((-\infty,-b]\cup[b,\infty)\big)$. For $z\in\Omega$ we have
$b^2-z^2\notin(-\infty,0]$, so the principal branch $r(z)=\sqrt{b^2-z^2}$ is holomorphic on $\Omega$ with $\Re r>0$. It extends
continuously to $\overline{\mathbb C_+}$ and to $\overline{\mathbb C_-}$ separately. For $|t|\ge b$ the boundary values
$r(t\pm i0)$ are purely imaginary, so $|e^{-\sigma r(t\pm i0)}|=1$; for $|t|<b$, $r(t)=\sqrt{b^2-t^2}\in(0,b]$.

*Claim:* $\Re r(z)>|\Im z|$ for $z\notin\mathbb R$. Write $z=x+iy$ with $y>0$ and $r=p+iq$ with $p>0$, so that
$p^2-q^2=b^2-x^2+y^2$ and $pq=-xy$. Suppose $p\le y$. If $x=0$, then $q=0$ and $p^2=b^2+y^2>y^2$, a contradiction. If $x\ne0$, then
$|q|=|x|y/p\ge|x|$, so $p^2-q^2\le y^2-x^2<b^2-x^2+y^2$, again a contradiction. The case $y<0$ follows from $r(\bar z)=\overline{r(z)}$.

*Step 2 (Hardy spaces).* $F(z)e^{i\sigma z}=\int_0^{2a}f(a-s)e^{2\pi izs}ds\in H^2(\mathbb C_+)$ by (F1); similarly
$F(z)e^{-i\sigma z}=\int_0^{2a}f(s-a)e^{-2\pi izs}ds\in H^2(\mathbb C_-)$. Let $G(z)=F(z)e^{-\sigma r(z)}$, holomorphic on $\Omega$.
On $\mathbb C_+$, $G=(Fe^{i\sigma z})\,B_+$ with $B_+=e^{-\sigma(r+iz)}$ and $|B_+|=e^{-\sigma(\Re r-\Im z)}<1$, so
$G|_{\mathbb C_+}\in H^2(\mathbb C_+)$. Likewise $G|_{\mathbb C_-}\in H^2(\mathbb C_-)$. $G$ is continuous on each closed half-plane,
with boundary values $g_\pm(t)=F(t)e^{-\sigma r(t\pm i0)}$. Thus $g_+=g_-$ on $(-b,b)$, and $|g_\pm(t)|=|F(t)|$ for $|t|>b$.

*Step 3 (Cauchy integral).* Put $\phi=g_+-g_-\in L^2(\mathbb R)$, so $\phi=0$ on $(-b,b)$ and $|\phi|\le2|F|$. By (F2) and its mirror,
$\frac1{2\pi i}\int\frac{\phi(t)}{t-z}dt=G(z)$ for all $z\notin\mathbb R$. Both sides are holomorphic on $\Omega$ (the left side because
$\phi$ vanishes on $(-b,b)$), so they agree on $\Omega$. In particular, for $x\in(-b,b)$,
$G(x)=\frac1{2\pi i}\int_{|t|\ge b}\frac{\phi(t)}{t-x}dt=\frac i2\,H\phi(x)$. By (F3),

$$\int_{-b}^b|G|^2\le\tfrac14\|\phi\|_2^2\le\int_{|t|>b}|F|^2 .$$

*Step 4.* For $|x|<b$, $|F(x)|=|G(x)|\,e^{\sigma\sqrt{b^2-x^2}}\le e^{\sigma b}|G(x)|$. Therefore
$\int_{-b}^b|F|^2\le e^{2\sigma b}\int_{|t|>b}|F|^2$, and $2\sigma b=4\pi ab=\pi T$. The bounds for $C$ follow from §2.2(b). ∎

Theorem A holds for every $a,b>0$; the condition $T\ge4/\pi$ is used only to absorb the $\tfrac32$.

## 4. Theorem B: lower bound for intervals [proved]

**Lemma KB (Fourier transform of the Kaiser–Bessel window).** For $\beta\ge0$ and $\omega\in\mathbb R$,

$$\int_{-1}^{1}I_0\big(\beta\sqrt{1-s^2}\big)e^{-i\omega s}ds=2S_\beta(\omega),\qquad S_\beta(\omega):=\sum_{n\ge0}\frac{(\beta^2-\omega^2)^n}{(2n+1)!}.$$

Equivalently, $S_\beta(\omega)=\frac{\sinh\sqrt{\beta^2-\omega^2}}{\sqrt{\beta^2-\omega^2}}$ for $|\omega|<\beta$, $S_\beta(\pm\beta)=1$, and
$S_\beta(\omega)=\frac{\sin\sqrt{\omega^2-\beta^2}}{\sqrt{\omega^2-\beta^2}}$ for $|\omega|>\beta$.

*Proof.* $I_0(\beta\sqrt{1-s^2})=\sum_k(\beta^2/4)^k(1-s^2)^k/(k!)^2$ converges uniformly on $[-1,1]$. Odd powers of $s$ integrate to
zero, and $\int_{-1}^1s^{2j}(1-s^2)^kds=\Gamma(j+\frac12)\,k!/\Gamma(j+k+\frac32)$. Using $\Gamma(j+\frac12)=(2j)!\sqrt\pi/(4^jj!)$ and
$\Gamma(n+\frac32)=(2n+1)!\sqrt\pi/(2\cdot4^nn!)$,

$$\frac1{(2j)!}\cdot\frac{\Gamma(j+\frac12)\,k!}{\Gamma(j+k+\frac32)}=\frac{2\cdot4^k\,k!\,(j+k)!}{j!\,(2j+2k+1)!}.$$

Hence the left side equals
$2\sum_{k,j\ge0}\beta^{2k}(-\omega^2)^j\frac{(j+k)!}{k!\,j!\,(2j+2k+1)!}=2\sum_n\frac{(\beta^2-\omega^2)^n}{(2n+1)!}$.
All rearrangements are justified by absolute convergence, since the double series of absolute values sums to
$\sum_n(\beta^2+\omega^2)^n/(2n+1)!<\infty$. ∎ (Also checked numerically to 15 digits; see §7.)

**Theorem B.** Let $E=[-a,a]$, $\Sigma=[-b,b]$ and $c:=2\pi ab=\pi T/2\ge2$ (i.e. $T\ge4/\pi$). Let
$f(x)=I_0\big(c\sqrt{1-x^2/a^2}\big)\chi_E(x)\in L^2(E)$. Then

$$\eta:=\frac{\int_{|\lambda|>b}|\hat f|^2}{\|f\|_2^2}\le\frac{(1+2\,\mathrm{arsinh}\,c)\sqrt c}{0.2477}\,e^{-2c},$$

and therefore

$$C(E,\Sigma)\ge\frac1\eta\ge\frac{0.2477\,e^{\pi T}}{(1+2\,\mathrm{arsinh}\,c)\sqrt c}\ge0.0573\,\frac{e^{\pi T}}{T}\ge\frac{e^{\pi T}}{18\,T}.$$

*Proof.* Substituting $x=as$ in Lemma KB gives $\hat f(\lambda)=2a\,S_c(2\pi a\lambda)$. With $\omega=2\pi a\lambda$, the band edge $\lambda=b$
corresponds to $\omega=c$, and $\|f\|^2=\frac{2a}{\pi}\int_{\mathbb R}S_c^2$ while $\int_{|\lambda|>b}|\hat f|^2=\frac{2a}\pi N$, where
$N:=\int_{|\omega|>c}S_c^2$. So $\eta=N/(N+D)\le N/D$ with $D:=\int_{|\omega|<c}S_c^2$.

*Bound on $N$.* Substitute $z=\sqrt{\omega^2-c^2}$, so $d\omega=z\,dz/\sqrt{z^2+c^2}$. Using $\sin^2z\le\min(z^2,1)$,

$$N=2\int_0^\infty\frac{\sin^2z}{z\sqrt{z^2+c^2}}dz\le2\Big[\int_0^1\frac zc\,dz+\int_1^\infty\frac{dz}{z\sqrt{z^2+c^2}}\Big]=\frac{1+2\,\mathrm{arsinh}\,c}{c},$$

since $-\frac1c\,\mathrm{arsinh}\frac cz$ is an antiderivative of $\frac1{z\sqrt{z^2+c^2}}$.

*Bound on $D$.* For $|\omega|\le c/2$ put $z=\sqrt{c^2-\omega^2}\in[\frac{\sqrt3}{2}c,c]$. Then $z\ge c-\omega^2/c\ge0$ (square both
sides; this is equivalent to $\omega^2\le c^2$). Hence

$$\frac{\sinh z}{z}=\frac{e^z(1-e^{-2z})}{2z}\ge\frac{1-e^{-\sqrt3c}}{2c}\,e^{c-\omega^2/c},$$

$$D\ge\frac{(1-e^{-\sqrt3c})^2}{4c^2}e^{2c}\int_{|\omega|\le c/2}e^{-2\omega^2/c}d\omega=\frac{(1-e^{-\sqrt3c})^2\sqrt\pi\,\mathrm{erf}(\sqrt{c/2})}{4\sqrt2}\,e^{2c}c^{-3/2}\ge0.2477\,e^{2c}c^{-3/2}$$

for $c\ge2$, using $(1-e^{-2\sqrt3})^2\ge0.93837$, $\mathrm{erf}(1)\ge0.84270$ and $0.93837\cdot0.84270\cdot\sqrt\pi/(4\sqrt2)\ge0.24777$.

Therefore $\eta\le N/D\le(1+2\,\mathrm{arsinh}\,c)\sqrt c\,e^{-2c}/0.2477$, and $C\ge1/\eta$ by §2.2(a).

*Simplification.* The function $g(c)=(1+2\,\mathrm{arsinh}\,c)/\sqrt c$ is decreasing on $[2,\infty)$, because
$g'(c)=c^{-3/2}\big(\frac{2c}{\sqrt{1+c^2}}-\frac{1+2\,\mathrm{arsinh}\,c}{2}\big)$ and:
for $c\in[2,2.5]$, $\frac{4c}{\sqrt{1+c^2}}\le\frac{10}{\sqrt{7.25}}<3.72<3.88<1+2\,\mathrm{arsinh}\,2$;
for $c\ge2.5$, $\frac{4c}{\sqrt{1+c^2}}<4<4.29<1+2\,\mathrm{arsinh}\,2.5$.
Hence $(1+2\,\mathrm{arsinh}\,c)\sqrt c=c\,g(c)\le g(2)\,c\le2.749\,c$, and

$$C\ge\frac{0.2477}{2.749}\cdot\frac{e^{2c}}c=\frac{0.2477}{2.749}\cdot\frac2\pi\cdot\frac{e^{\pi T}}T\ge0.0573\,\frac{e^{\pi T}}T\ge\frac{e^{\pi T}}{18T}. \qquad ∎$$

The Kaiser–Bessel window is close to optimal: numerically, $\eta/(1-\lambda_0(c))\in[1.01,1.48]$ for $c\in[2,14]$, where
$\lambda_0=\kappa^2$ is the top eigenvalue of the time–band limiting operator (§7) [numerical].

## 5. Corollary C: claim (C1) and the sharp exponent [proved]

Take intervals with $T=4ab$ and any $\delta\in(0,\pi/2)$. Theorem B gives
$C(E,\Sigma)\,e^{-(\pi/2+\delta)T}\ge e^{(\pi/2-\delta)T}/(18T)\to\infty$ as $T\to\infty$, so no constant $A_\delta$ can work. The
conjecture therefore fails for every $\delta<\pi/2$; one failing $\delta$ already refutes "for every $\delta>0$".

By Theorems A and B, $\pi T-\log(18T)\le\log C(E,\Sigma)\le\pi T+\log2.03$ for $T\ge4/\pi$, so $\log C(E,\Sigma)/T\to\pi$. The sharp
exponent for intervals is $\pi$, twice Nazarov's conjectured $\pi/2$. Nazarov's Gaussian example $e^{-\pi x^2}$ only produces
$e^{(\pi/2)T}$ up to polynomial factors; prolate-type functions (here the Kaiser–Bessel window) concentrate better.

*Context (classical, not used in the proofs).* Slepian (1965) and Fuchs (1964) give $1-\lambda_0(c)\sim4\sqrt{\pi c}\,e^{-2c}$ with
$c=2\pi ab$. Combined with §2.2 this yields $C\sim e^{\pi T}/(\pi\sqrt{2T})$. So the true size is $e^{\pi T}/\sqrt T$: the polynomial
factors $1/T$ and $1+T$ in (C2) are not sharp, but (C2) as stated is true.

## 6. Theorem D: one interval, the other set arbitrary [proved]

**Lemma R (Remez-type bound with an open exceptional set).** Let $a>0$, $\sigma=2\pi a$, $f\in L^2([-a,a])$ and $F=\hat f$. Let
$U\subset\mathbb R$ be open and nonempty with $|U|<\infty$, put $K=\mathbb R\setminus U$ and $m=\sup_K|F|$. Then

$$\sup_{\mathbb R}|F|\le m\,e^{\frac\pi4\sigma|U|}.$$

*Proof.* If $m=0$, then $F$ vanishes on $K$, a set of positive measure, so $F\equiv0$. Assume $m>0$ and fix $\gamma>\pi|U|/4$.

(i) $|F(z)|\le\|f\|_1e^{\sigma|\Im z|}$ for all $z\in\mathbb C$.

(ii) *A bathtub estimate.* For $x\in U$ let $L_\pm(x)=|U\cap(x,\pm\infty)|$; both are positive because $U$ is open. Let
$g(x)=\frac1\pi\int_K\frac{dt}{(x-t)^2}$. The set $\{r>0:x+r\in K\}$ has complement of measure $L_+$ in $(0,\infty)$, and $r^{-2}$ is
decreasing, so $\int_{K\cap(x,\infty)}\frac{dt}{(t-x)^2}\ge\int_{L_+}^\infty\frac{dr}{r^2}=\frac1{L_+}$; the same holds on the left. Hence

$$g(x)\ge\frac1\pi\Big(\frac1{L_+}+\frac1{L_-}\Big)\ge\frac{4}{\pi(L_++L_-)}=\frac4{\pi|U|},\qquad\text{so}\qquad \gamma\,g(x)>1 .$$

(iii) *A superharmonic majorant.* $\Omega:=\mathbb C\setminus K$ is a domain because $U\ne\emptyset$. For $z=x+iy$ define

$$V(z)=|y|+\gamma-\frac\gamma\pi\int_K\frac{|y|\,dt}{(x-t)^2+y^2}\quad(y\ne0),\qquad V=\gamma\ \text{on }U .$$

Equivalently $V=|y|+\gamma\,\omega_U$, where $\omega_U$ is the harmonic measure of $U$ for the half-plane containing $z$. $V$ is
continuous on $\Omega$, satisfies $V\ge|y|\ge0$, and is harmonic on $\mathbb C\setminus\mathbb R$. Fix $x_0\in U$ and a disc
$D=D(x_0,\rho)$ with $2\rho<\mathrm{dist}(x_0,K)$. On $D$ we have $V-\gamma=\mathrm{sgn}(y)\,\phi$, where

$$\phi(z)=y-\frac\gamma\pi\int_K\frac{y\,dt}{(x-t)^2+y^2}=\Im z+\frac\gamma\pi\int_K\Im\frac1{z-t}\,dt .$$

$\phi$ is harmonic on $D$ (the integrand is harmonic in $z\in D$ and $O(t^{-2})$ uniformly), odd in $y$, and
$\partial_y\phi(x_0)=1-\gamma g(x_0)<0$. Since $\phi$ is odd, its expansion has no cosine terms:
$\phi(x_0+re^{i\theta})=\sum_{n\ge1}b_nr^n\sin n\theta$ with $b_1=\partial_y\phi(x_0)$. Hence, for small $r$,

$$\frac1{2\pi}\int_0^{2\pi}V(x_0+re^{i\theta})\,d\theta-V(x_0)=\frac1\pi\int_0^\pi\phi(x_0+re^{i\theta})\,d\theta=\sum_{n\ \mathrm{odd}}\frac{2b_n}{n\pi}r^n=\frac{2b_1}{\pi}r+O(r^3)<0 .$$

So $V$ satisfies the local super-mean-value inequality at every point of $\Omega$, i.e. $V$ is superharmonic on $\Omega$ (F5).

(iv) *Maximum principle.* $u=\log|F|-\log m-\sigma V$ is subharmonic on $\Omega$, and $u\le\log(\|f\|_1/m)$ by (i) and $V\ge|y|$. For
$t\in K$, $\limsup_{z\to t}u(z)\le\log|F(t)|-\log m\le0$, by continuity of $F$ and $V\ge0$. The boundary
$\partial_\infty\Omega=K\cup\{\infty\}$ is non-polar since $|K|=\infty$, and $\{\infty\}$ is polar. By (F4), $u\le0$ on $\Omega$, i.e.
$|F(x)|\le m\,e^{\sigma\gamma}$ for $x\in U$; trivially $|F|\le m$ on $K$. Let $\gamma\downarrow\pi|U|/4$. ∎

For $U=(-b,b)$ the sharp bound is $\cosh(\sigma b)\le e^{\sigma b}$, whereas Lemma R gives $e^{(\pi/2)\sigma b}$. The loss comes only from
$V$ being a crude majorant of the Phragmén–Lindelöf function $h_U$ of $\Omega$ (for an interval, $h_U(0)=|U|/2$ while $V=\pi|U|/4$).

**Theorem D.** Let $E$ be an interval and $\Sigma$ measurable with $0<|\Sigma|<\infty$, and let $T=|E||\Sigma|$. For every
$\delta\in(0,1]$,

$$C'(E,\Sigma)\le\delta^{-1}e^{\frac{\pi^2}{2}(1+2\delta)T},\qquad C(E,\Sigma)\le\big(2\delta^{-1}+\tfrac32\big)\,e^{\frac{\pi^2}{2}(1+2\delta)T}.$$

In particular, with $\delta_*=\frac2\pi-\frac12\approx0.1366$ we get $\frac{\pi^2}{2}(1+2\delta_*)=2\pi$ and $2/\delta_*+\frac32<16.15$, so
$C(E,\Sigma)\le16.2\,e^{2\pi T}$. With $\delta=\delta'/\pi^2$ we get $C\le(\frac{2\pi^2}{\delta'}+\frac32)\,e^{(\pi^2/2+\delta')T}$ for
$0<\delta'\le\pi^2$. By §2.1(ii) the same bounds hold when $\Sigma$ is an interval and $E$ is arbitrary with $0<|E|<\infty$. If the
arbitrary set is null, then $C\le1$ trivially.

*Proof.* By §2.1(i) we may take $E=[-a,a]$. Then $\sigma=2\pi a=\pi|E|$, and with $s=|\Sigma|$ we have $\sigma s=\pi T$. Let
$0\ne f\in L^2(E)$ and $F=\hat f$. Then $N:=\int_{\mathbb R\setminus\Sigma}|F|^2>0$; otherwise $F=0$ a.e. on a set of infinite measure,
forcing $F\equiv0$.

Put $\lambda=N/(\delta s)$ and $A=\{t\notin\Sigma:|F(t)|^2>\lambda\}$. By Chebyshev, $|A|\le N/\lambda=\delta s$. Choose an open set
$U\supset\Sigma\cup A$ with $|U|\le(1+2\delta)s$ (F6). Then $|F|^2\le\lambda$ pointwise on $K=\mathbb R\setminus U$. Lemma R gives
$\sup|F|^2\le\lambda e^{\frac\pi2\sigma|U|}\le\lambda e^{\frac\pi2(1+2\delta)\sigma s}$. Hence

$$\int_\Sigma|F|^2\le s\,\sup|F|^2\le\delta^{-1}e^{\frac{\pi^2}{2}(1+2\delta)T}\,N .$$

The bound for $C$ then follows from §2.2(b). ∎

Hence (C3) holds, with $A_\delta=16.2$ for every $\delta\ge0$.

**[not proved] Remark.** Suppose one had the symmetrization estimate $\sup h_U\le|U|/2$ for the Phragmén–Lindelöf majorant of
$\mathbb C\setminus(\mathbb R\setminus U)$. This is expected from Brascamp–Lieb–Luttinger-type rearrangement for the Cauchy process;
I sketched, but did not complete, a comb-map flux proof for finite unions of intervals. The argument above would then give
$C\le A_\delta e^{(\pi+\delta)T}$ whenever one set is an interval. This is not claimed.

## 7. Numerical sanity checks [numerical]

Method: Nyström discretization of the kernel $\sin(c(x-y))/(\pi(x-y))$ on $[-1,1]$ with 160 Gauss–Legendre nodes in double precision,
where $c=2\pi ab=\pi T/2$; mpmath quadrature for the Kaiser–Bessel quantities. This is evidence only.

**Table 1 (intervals).** $C=1/(1-\sqrt{\lambda_0})$ and $C'=\lambda_0/(1-\lambda_0)$.

| $c$ | $T$ | $1-\lambda_0$ | $4\sqrt{\pi c}e^{-2c}$ | $C$ | $Ce^{-\pi T}$ | $CTe^{-\pi T}$ | $C'e^{-\pi T}$ |
|---|---|---|---|---|---|---|---|
| 1 | 0.637 | 4.274e-1 | 9.60e-1 | 4.110 | 0.556 | 0.354 | 0.181 |
| 2 | 1.273 | 1.194e-1 | 1.84e-1 | 16.23 | 0.297 | 0.378 | 0.135 |
| 3 | 1.910 | 2.417e-2 | 3.04e-2 | 82.24 | 0.204 | 0.389 | 0.100 |
| 4 | 2.546 | 4.115e-3 | 4.76e-3 | 485.6 | 0.163 | 0.415 | 0.081 |
| 6 | 3.820 | 9.812e-5 | 1.07e-4 | 2.038e4 | 0.125 | 0.478 | 0.063 |
| 10 | 6.366 | 4.409e-8 | 4.62e-8 | 4.536e7 | 0.0935 | 0.595 | 0.047 |
| 14 | 8.913 | 1.775e-11 | 1.83e-11 | 1.127e11 | 0.0779 | 0.694 | 0.039 |

Over $T\ge4/\pi$, $\inf C\,T\,e^{-\pi T}\approx0.378$ and $\sup C\,e^{-\pi T}/(1+T)\approx0.131$, both attained at $T=4/\pi$. So the
best possible constants in (C2) satisfy $c_1\lesssim0.378$ and $c_2\gtrsim0.131$; a stated $c_1>0.379$ or $c_2<0.130$ would be false.
$C'e^{-\pi T}<1$ in all cases, consistent with Theorem A.

**Table 2 (Kaiser–Bessel window).** Lemma KB was checked at $(c,\omega)\in\{(3,1),(3,5),(7.5,7.4),(2,0)\}$ to 15 digits. The ratio
$\eta/(1-\lambda_0)$ equals $1.013, 1.055, 1.114, 1.224, 1.309, 1.376, 1.478$ for $c=2,3,4,6,8,10,14$. The analytic bounds hold with
margin: for example at $c=2$, $N=1.309\le1.944$ and $D=9.51\ge4.78$; at $c=10$, $1/\eta=1.65\cdot10^7\ge0.0573e^{\pi T}/T=4.37\cdot10^6$.

**Table 3 (claim C3).** With $E=[-\frac12,\frac12]$ and $\Sigma$ a union of one, two or four intervals (various gaps) of total length
$T\in\{2,3,4,5\}$: $C'e^{-\pi T}\le0.097$, attained by the single interval. In every configuration tried the single interval was the
largest, in line with the [not proved] remark. All values were far below Theorem D's bound (for example $T=2$: $C'\le51.8$ against
the bound $2.1\cdot10^6$).

## 8. Phase-1 verdict (own reconstruction, before reading any constructor file)

* (C1): reconstructed [proved].
* (C2): reconstructed with $c_1=1/18$ and $c_2=2.03$, in a stronger form without the factor $1+T$ [proved].
* (C3): reconstructed with $A_\delta=16.2$ for all $\delta\ge0$, in a stronger form with exponent $\pi^2/2+\delta$ [proved].

Points to check in the constructor's file:
1. Its explicit constants must satisfy $c_1\le0.378$ and $c_2\ge0.131$ (numerics at $T=4/\pi$).
2. The Fourier identity for its test function.
3. The passage between $C$ and $C'$.
4. For (C3), the conversion from $L^2$ to sup norm. The harmonic-measure densities blow up like $|t-t_0|^{-1/2}$ at endpoints of
   the exceptional set, and a Cantor-type $\Sigma$ has no usable neighbourhoods; the Chebyshev plus outer-regularity route above
   avoids both problems.

---

# Phase 2 — comparison with `constructor_A.md`

`constructor_A.md` was read only after Sections 0–8 above had been written; no other file in this folder was read. The version
audited is the file as present in this run (§0–§13). Its claims A1–A7 (§2–§8) give (C1) and (C2), and §12.2 / B2 gives (C3). The
following are not audited here:
* A8 (§9), a remark on other methods;
* A10 (§11), which lies outside the claim;
* B1, B3 and B4, labelled conditional;
* A9 and B5, which are numerical;
* B6, labelled failed.

## P2.1 Line-by-line checks of the constructor's proofs

* **§2, Proposition 2.1 (two projections).**
  * The upper bound $D(f)\ge(1-\gamma)\|f\|^2$ is the same argument as my §2.2(b).
  * The lower-bound vector $f=x+Qx/\|Qx\|$ is correct: $\|f\|^2=2+2t$, $Qf=(1+t)y$, $\|Pf\|\ge1+t$, hence $D(f)\le(1-t)\|f\|^2$.
  * (c) and (d) are correct.
* **§3 (identification with the sinc operator).** $\|P_EP_{\hat\Sigma}\|^2=\lambda_0(2\pi ab)$ is correct. The constructor's values
  $C=16.23$, $3087.9$ and $4.536\cdot10^7$ at $c=2,5,10$ agree with my independent Table 1.
* **§4, Lemma 4.1 (Kaiser–Bessel transform via the sphere).** Correct: Archimedes push-forward, analytic continuation in
  $\zeta\in\mathbb C^3$, and $\zeta=(c,0,-i\xi)$. It is the same identity as my Lemma KB, which I proved by power series.
* **§5, Proposition 5.1.**
  * $\mathrm{Out}\le8(\log c+\frac32)/c$ (split at $1$ and $c$) is correct.
  * $\mathrm{In}\ge\sqrt\pi(1-e^{-c})^2\mathrm{erf}(\sqrt c)\,e^{2c}c^{-3/2}$ is correct: I re-derived the restriction $w\in[c/2,c]$,
    $c^2-w^2\le2c(c-w)$, and $\int_0^{c/2}e^{-2s}s^{-1/2}ds=\sqrt{\pi/2}\,\mathrm{erf}\sqrt c$.
  * The constants are correct: $(1-e^{-2})^2\mathrm{erf}(\sqrt2)=0.7136$, $h(2)=1.5508$, $h$ is decreasing for $c>e^{1/2}$, and
    $\frac8{\sqrt\pi}\cdot\frac{1.56}{0.71}=9.917\le10$.
  * Hence $C\ge\frac1{1-\lambda_0}\ge\frac{e^{\pi L}}{5\pi L}$ for $L\ge4/\pi$. Correct.
* **§6, Lemma 6.1.**
  * The conformal map $r\sin w$ of the strip and the majorant $r\cos\sigma\cosh\eta\ge|\Im\varphi|$ are correct.
  * I recomputed the strip Poisson density at real points, $\cos\sigma_0/(2\pi(\cosh\eta\mp\sin\sigma_0))$, and its push-forward
    $\rho_r(x,t)=\frac{\sqrt{r^2-x^2}}{\pi|t-x|\sqrt{t^2-r^2}}$, which has mass 1.
  * The Phragmén–Lindelöf step with $\epsilon\,\Re\cos(w/2)\ge\epsilon\cosh(\eta/2)/\sqrt2$ is correct, as is Jensen with the
    truncation $b_N=\max(\log|F|,-N)$.
* **§6, Proposition 6.2.**
  * Averaging the slit endpoint over $r\in[c+\frac12,c+1]$ correctly tames the $(|t|-r)^{-1/2}$ singularity.
  * The bound $\bar\rho\le\frac{4(c+1)}{\pi\sqrt{c+1/2}}$ (via $|t-x|\ge T$, $t^2-r^2\ge(|t|-r)(2c+1)$, $\sqrt a-\sqrt b\le\sqrt{a-b}$),
    the Gaussian bound $\sqrt{R^2-x^2}\le R-\frac{x^2}{2R}$, and the constants $19.26$ and $20$ are all correct.
  * Hence $C'\le M(c)$ and $C\le2(1+M)\le39(1+\frac{\pi L}2)e^{\pi L}$ for $L\ge2/\pi$.
* **§7–§8.** These are correct consequences of the above. The refuting function is correct.
* **§12.2, Proposition 12.2.** Each step re-derived:
  * The lattice-averaging constant $D_\delta=(1+\delta)(1+2\delta)/\delta$ for $v$ uniform on $(1,1+\delta)$, including the factor
    $1/\delta$ from the density.
  * $\mathcal M$ is consecutive with $n\le L/a+1$.
  * Markov gives probability $\ge\frac12$, and Chebyshev gives $\mu(F')\ge1-\beta$.
  * Erdélyi's theorem is applied with $s=2\pi\beta\in(0,\pi)$.
  * $T_{2N}(\sec x)\le\tan(\frac\pi4+\frac x2)^{2N}$ with $2N\le n$, and $\log\tan(\frac\pi4+u)=\int_0^u2\sec2w\,dw\le2u\sec2u$.
  * The final constant $\Theta$ is correct.

  **Citation check.** I verified the citation at the source (arXiv:1809.07466). Its Theorem 2.3 gives
  $\max_K|R|\le T_{2n}(\sec(s/2))$ for every complex trigonometric polynomial $R$ of degree $\le n$ with
  $m(\{|R|\le1\})\ge2\pi-s$, $s\in(0,\pi)$. The $\sec(s/4)$ version for non-even $R$ is stated there as open. This matches the
  constructor's quotation and hypotheses exactly.

No error was found in any step that the level-1 claims depend on.

## P2.2 Comparison of mechanisms

| claim | constructor A | this blind reconstruction |
|---|---|---|
| (C2) lower | Kaiser–Bessel window; $C\ge1/(1-\lambda_0)\ge e^{\pi T}/(5\pi T)$ | same window (found independently); $C\ge e^{\pi T}/(18T)$ |
| (C2) upper | two-slit harmonic measure, Jensen, averaging the slit endpoint: $C\le39(1+\frac{\pi T}2)e^{\pi T}$ | Cauchy integral of the Hardy-space function $Fe^{-\sigma\sqrt{b^2-z^2}}$ plus the Hilbert transform: $C'\le e^{\pi T}$, $C\le2e^{\pi T}+\frac32$ |
| (C3) | random periodization plus Erdélyi's Remez inequality: $C\le A_\eta e^{(2\pi+\eta)T}$ | Chebyshev, outer regularity, and a superharmonic majorant on $\mathbb C\setminus(\mathbb R\setminus U)$ (Lemma R): $C\le16.2\,e^{2\pi T}$ and $C\le A_\delta e^{(\pi^2/2+\delta)T}$ |

The two routes agree on everything claimed. All constants are consistent with the numerics at $T=4/\pi$:

* $c_1$: theirs is $1/(5\pi)\approx0.064$ and mine is $1/18\approx0.056$, both $\le0.378$.
* $c_2$ in the form $c_2(1+T)$: theirs is $39\pi/2\approx61.3$ (since $1+\frac{\pi T}2\le\frac\pi2(1+T)$) and mine is $2.03$, both
  $\ge0.131$.

The asymptotics $C\sim e^{\pi T}/(\pi\sqrt{2T})$ agree (their Remark 7.3, my §5).

## P2.3 Verdicts (level 1)

* **(C1) VALID.** The independent reconstruction succeeded and agrees.
* **(C2) VALID.** The independent reconstruction succeeded and agrees. The constructor's explicit constants
  ($c_1=1/(5\pi)$; $C\le39(1+\frac{\pi T}{2})e^{\pi T}\le\frac{39\pi}2(1+T)e^{\pi T}$) were checked line by line.
* **(C3) VALID.** The independent reconstruction succeeded by a different mechanism that does not use Erdélyi's theorem, and gives a
  stronger exponent. The constructor's proof was checked line by line and its one external citation was verified at the source.

## P2.4 Remarks for the coordinator (not errors)

1. Two strengthenings are available from this file. They are [proved] here but have not yet been through a hostile audit.
   * Intervals: $C'\le e^{\pi T}$ for all $a,b$, which removes the factor $1+T$ from the upper bound in (C2).
   * One set an interval: the unconditional exponent improves from $2\pi+\eta$ to $\pi^2/2+\delta\approx4.93+\delta$ (Lemma R and
     Theorem D). This would update the last sentence of the constructor's §12.6, which lists exponent $2\pi$ (§12.2) as the only
     unconditional one-interval improvement.
2. The constructor's exponent-$\pi$ statement for one interval (B1) rests on an unrefereed 2026 preprint and was not audited.
3. The constructor's §11 / A10 (Nazarov's small-product display) is outside the claim. A spot check agrees with it: at $c=0.25$,
   $m=0.159$, the true $C=1.66$ exceeds $(1-m)^{-1/2}=1.09$.

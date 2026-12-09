COORDINATOR STATUS (2026-12-09 10:01 PT): VERIFIED (hostile A + blind A): C₀₀, C₀ < 5.0543; explicit δ(ε) for ε > 83.70° via the Ortel–Smith linear-moment argument (A1 credited to OS88 §2); C2; A6; C1, C3. N062 PARTIAL (modest, incremental). Open: small sectors (half-plane lemma).
STATUS (2026-12-09, note-writer + constructor A first pass complete; nothing audited): N062 remains OPEN (literature checked
December 2026).
- New, unaudited: a direct proof that $\delta(\varepsilon)>0$ for $\varepsilon>83.70^\circ$ with explicit $\delta$ (A1, A2'), and $C_0\le5.6114$ (A4).
- The numerics show no sign of $\delta(\varepsilon)\to0$, but do not decide the Question (B2).
- Smallest missing lemma: the half-plane inequality (L) (§6).

# Target bergman-angular-mass — Marshall–Smith angular-mass inequality without univalence (N062)

Curated by Paata Ivanisvili

Status: literature verdict STILL OPEN (`problems/N062-marshall-smith-angular-mass-inequality-without-u/problem.tex`, openness
checked 2026-12-06; re-checked December 2026). Attack launched 2026-12-09. Claim tags: **[proved]** (pointer to a written proof;
"proved" means "complete argument written, awaiting hostile audit + blind reconstruction" per `targets/ROLES.md`),
**[conditional on X]**, **[numerical]**, **[failed]**, **[to prove]**.

## 1. Source (verbatim)

F. Nazarov, M. Sodin, *Coarse equidistribution of the argument of entire functions of finite order*, Mat. Fiz. Anal. Geom.
11 (2004) 492–506, arXiv:math/0410341, Section 1, last paragraph before "Organization of the paper":

> [...] a result of Marshall and Smith [MS99] that says that for any univalent analytic function $f$ in $\mathbb D$ and any sector
> $S$ of opening $\alpha$, $\iint_{f^{-1}S}|f|\,dA\ge\kappa(\alpha)\iint_{\mathbb D}|f|\,dA$ (1.6), where $\kappa$ depends only on
> $\alpha$. It remains an open question whether (1.6) persists for arbitrary analytic functions $f$ in $\mathbb D$ vanishing at the
> origin.

D. E. Marshall, W. Smith, *The angular distribution of mass by Bergman functions*, Rev. Mat. Iberoam. 15 (1999) 93–116,
DOI 10.4171/rmi/251 (open access; read in full for this note), p. 94:

> it is an open problem to prove (1.1) without the restriction that $f$ be univalent. This is equivalent to a conjecture regarding
> quasiconformal mappings made by M. Ortel and the second author in [OS].

## 2. Precise statement

Notation. $\mathbb D$ unit disk, $dA$ Lebesgue area measure (so $A(\mathbb D)=\pi$). $L^1_a$ = analytic $f$ on $\mathbb D$ with
$\|f\|_1=\int_{\mathbb D}|f|\,dA<\infty$. For $\varepsilon\in(0,\pi)$, $\Sigma_\varepsilon=\{w\ne0:|\arg w|<\varepsilon\}$ (opening
$2\varepsilon$). Angular mass measure (MS99 notation): $\mu_f(E)=\int_{f^{-1}(E)}|f|\,dA$. Define
$$\delta(\varepsilon)=\inf\Big\{\frac{\mu_f(\Sigma_\varepsilon)}{\|f\|_1}:\ f\in L^1_a,\ f(0)=0,\ f\not\equiv0\Big\}.$$

**Question (N062).** Is $\delta(\varepsilon)>0$ for every $\varepsilon\in(0,\pi)$?

Elementary remarks (all [proved], one line each).
- Rotation: $L^1_a$ and the constraint $f(0)=0$ are invariant under $f\mapsto e^{-i\theta}f$, so $\delta(\varepsilon)$ is the same for every
  sector of half-opening $\varepsilon$ with vertex $0$. $\delta$ is non-decreasing in $\varepsilon$.
- $\delta(\varepsilon)\le\varepsilon/\pi$ (test $f(z)=z$, or $z^n$).
- Complement form: $\mu_f(\{\arg w=\pm\varepsilon\})=0$ for $f\not\equiv0$ (the set $\{f\in\partial\Sigma_\varepsilon\}$ is a null set), so
  $\delta(\varepsilon)=1-\sup_f\mu_f(\overline{\Sigma_{\pi-\varepsilon}})/\|f\|_1$: the Question asks whether a Bergman function vanishing at $0$
  can put almost all of its mass into a closed sector of opening $<2\pi$.
- The condition $f(0)=0$ cannot be dropped ($f\equiv-1$). It enters only through $\int_{\mathbb D}f\,dA=\pi f(0)=0$ and through the
  fact that $f$ covers a neighbourhood of $0$.

Equivalent forms (see §3.3 and the ledger): (i) no sequence $f_n$, $f_n(0)=0$, $\|f_n\|_1=1$, $\mu_{f_n}(\Sigma_\varepsilon)\to0$
(any such sequence tends to $0$ locally uniformly, MS99 p. 96); (ii) the Ortel–Smith density conjecture (§3.3); (iii) uniform
positivity over polynomials of degree $\le n$, uniformly in $n$ (claim C1).

## 3. Known results (exact hypotheses, checked against MS99)

### 3.1 Univalent case
**[MS99, Thm 1.1].** For every $\varepsilon>0$ there is $\delta>0$ such that if $f\in L^1_a$ is univalent and $f(0)=0$, then
$\mu_f(\Sigma_\varepsilon)>\delta\|f\|_1$. No explicit $\delta$. Proof (MS99 §3): normalise $\operatorname{dist}(0,\partial f(\mathbb D))=1$;
annuli $A_n=\{(1+\varepsilon)^{n-1}<|w|<(1+\varepsilon)^n\}$; "dominant Whitney squares" $Q_n\subset A_n\cap\Sigma_\varepsilon\cap f(\mathbb D)$;
covering of $f(\mathbb D)$ by sets $\Omega_n$ (hyperbolic neighbourhoods of radius $100/\varepsilon$ of $Q_n$, followed along hyperbolic geodesics to
$0$); Lemma 3.1 $\mu_f(\Omega_n)\le C(\varepsilon)\mu_f(Q_n)$, proved with the Koebe distortion theorem, area estimates via hyperbolic
distance and harmonic measure ((2.1), (2.2)), Carleman–Tsuji, Beurling's extremal-distance estimate, and a three-case analysis.
Univalence is used through Koebe distortion (Thm 2.1) and the comparison of hyperbolic and quasi-hyperbolic distance (2.3).

**[MS99, Ex. 4.3]** (the $p>1$ analogue fails, even for univalent $f$): for $p>1$, $\varepsilon_n=\pi\frac{p-1}{p}(1+\frac1n)$, the
Riemann maps $f_n:\mathbb D\to\mathbb C\setminus(1+\overline{\Sigma_{\varepsilon_n}})$ with $f_n(0)=0$ satisfy $\|f_n\|_p\to\infty$
while $\int_{f_n^{-1}(\Sigma_{(p-1)\pi/2p})}|f_n|^p\,dA\le2^p\pi$. Hence any proof must use the exponent $p=1$ in an essential way.

**[MS99, Ex. 4.1, 4.2]**: infinitely many dominant squares are needed, the hyperbolic radius must tend to $\infty$ as
$\varepsilon\to0$, and circular symmetrization does not help (the symmetrization of an $L^1_a$ function need not be in $L^1_a$).

### 3.2 Wide sectors, all $f$
**[MS99, (1.2)].** There are positive constants $C,\eta$ such that $C\,\mu_f(\Sigma_{\pi/2-\eta})\ge\|f\|_1$ for all $f\in L^1_a$ with
$f(0)=0$. MS99 deduce this from [OS88] by the duality argument of §3.3 and give no values of $C,\eta$.

**The constant $C_0$** (MS99 p. 95, quoting OS88): $C_0$ is the infimum of the constants $C$ such that
$\int_{\mathbb D}|f|\,dA\le C\int_{\mathbb D}|\operatorname{Re}f|\,dA$ for all $f\in L^1_a$ with $\operatorname{Im}f(0)=0$. That $C_0<\infty$ is
the $p=1$ case of the Hardy–Littlewood theorem on conjugate functions in Bergman spaces (true for all $0<p<\infty$ in $L^p(dA)$,
unlike the Hardy space). We also use $C_{00}\le C_0$, the same constant restricted to $f(0)=0$.
- No numerical value of $C_0$ is given in MS99.
- Known upper bounds: $C_0<204$ (the "simple proof" in OS88, as reported by Huang–Taniguchi, Kyoto J. Math. 35 (1995)) and
  $C_0<7$ (OS88 p. 1: "one can learn that $C(B)<7$ from [Ax] (see Theorem 1.21)", Axler's 1988 survey).
- Lower bound: $f(z)=iz$ gives $C_{00}\ge\pi/2$.
- Our bounds: $C_{00}\le5.0543$, $C_0\le5.6114$, $C_{00}\ge2.135$ numerically (constructor_A A2, A4, A5).

### 3.3 Extremal dilatations and the equivalence
**[HKRS; MS99, Thm 1.2].** A dilatation $\kappa$ ($\|\kappa\|_\infty<1$) is extremal iff (1) $\kappa=k\bar f/|f|$ a.e. for some
$f\in L^1_a$, $k\in[0,1)$ (Teichmüller form), or (2) there are $f_n\in L^1_a$, $f_n\to0$ locally uniformly, $\|f_n\|_1=1$,
$\int_{\mathbb D}\kappa f_n\,dA\to\|\kappa\|_\infty$ (degenerating Hamilton sequence). (The pairing is $\int\kappa f$; the PDF text
extraction drops the bar in (1); the convention is forced by (2).)

**[OS88, as quoted in MS99 Thm 1.3].** Let $\kappa$ be bounded measurable, $\pi/2<\theta<\pi/2+\arctan\frac1{2C_0}$, and
$\kappa(z)\in\Sigma_\theta\cup\{0\}$ for a.e. $z$. Then $\kappa$ is extremal iff $\kappa=k\bar f/|f|$ with $k\in[0,1)$, $f\in L^1_a$.

**[Hu93, as quoted in MS99 p. 95].** The same with $\pi/2+\arctan\frac1{2C_0}$ replaced by the larger $\pi/2+\arcsin\frac1{2C_0-1}$.
(X. Huang, "The image domain of an extremal dilatation", Adv. in Math. (China) 22 (1993) 435–440; not seen by us.)

The statement is checked at the source in Huang's note in RIMS Kôkyûroku 882 (1994) 125–131, Theorem 3, quoting Hu93:
- $\|\kappa\|_\infty=k<1$ and $\pi/2<\theta<\pi/2+\arcsin\frac1{2C(B)-1}$;
- $\kappa(z)\in S^k[-\theta,\theta]\cup S^{k'}(\theta,2\pi-\theta)\cup\{0\}$ a.e. for some $k'<k$;
- then $\kappa$ is extremal iff $\kappa=k\,\overline{f}/|f|$ with $f\in L^1_a$, $\|f\|_1=1$.

This is slightly stronger than the MS99 quote, which is the case $k'=0$. $C(B)=C_0$, with the same pairing $\int f\kappa$. The
proof was not seen.

**[OS88 conjecture].** $\pi/2+\arctan\frac1{2C_0}$ can be replaced by $\pi$: the arguments of an extremal dilatation not of
Teichmüller form are dense in the unit circle.

**[MS99 pp. 95–96] Equivalence** (sketch in MS99, both directions):
- (Question yes $\Rightarrow$ conjecture) If $\kappa$ omits $\Sigma_{2\varepsilon}$ and $f(0)=0$, $\|f\|_1=1$, then
  $\operatorname{Re}\int\kappa f\le\|\kappa\|_\infty(1-(1-\cos\varepsilon)\mu_f(\Sigma_\varepsilon))\le\|\kappa\|_\infty(1-(1-\cos\varepsilon)\delta(\varepsilon))$, so
  condition (2) fails (after replacing $f_n$ by $f_n-f_n(0)$).
- (Conjecture $\Rightarrow$ Question yes) A counterexample sequence $f_n$ must tend to $0$ locally uniformly (a normal limit $f$ has
  $\mu_f(\Sigma_\varepsilon)=0$ and $f(0)=0$, hence $f\equiv0$); "approximating $f_n/|f_n|$ on an appropriate sequence of annuli while
  omitting values in $\Sigma_\varepsilon$" gives an extremal $\kappa$ omitting $\Sigma_\varepsilon$, not of Teichmüller form.
- Combined with OS88 this gives (1.2). With Hu93 in place of OS88 the same argument should give every
  $\varepsilon>\pi/2-\arcsin\frac1{2C_0-1}$ (reading of the openness check; made rigorous in claim A3 below).

### 3.4 Related
- **[NS04, Thm 1.5]** (unweighted): for analytic $f\not\equiv0$ in $\mathbb D$ with $f(0)=0$, and a sector $S$ of opening $\alpha$,
  $A(f^{-1}S)/A(\mathbb D)\ge c\alpha/\log\beta^*$, where $\beta=\log(\sup_{\mathbb D}|f|/\max_{\frac12\mathbb D}|f|)$, $\beta^*=\max(\beta,2)$.
  The bound depends on the doubling exponent and is for area, not for $|f|\,dA$. Half-plane case: [NPS05, Thm 2.2].
- Openness: citing works of MS99 (12) and OS88 (9) in OpenAlex as of 2026-12-06 do not treat non-univalent $f$ (problem file).
  Our own re-check (2026-12-09: OpenAlex citers, arXiv, web) found nothing on non-univalent $f$, on explicit sector ranges, or on
  bounds $C_0<7$. Details in `constructor_A.md` §5.

## 4. Case split
- **(W) Wide sectors**, $\varepsilon$ close to $\pi/2$ or larger. Here a "linear-moment" method works: the only inputs are
  $\int_{\mathbb D}f\,dA=0$ and a Riesz-type inequality $\|f\|_1\le C\|\operatorname{Re}f\|_1$. Tractable; goal: explicit range and explicit
  $\delta$ (claims A1–A3), explicit bounds on $C_{00}$, $C_0$ (A2, A4).
- **(N) Narrow sectors, general $f$.** Equivalent to the OS88 conjecture; open since 1988. A counterexample sequence must
  degenerate (mass escapes to $\partial\mathbb D$). Sub-cases: (N1) mass concentrating near one boundary point at a small scale, i.e. the
  half-plane problem (claim B1: a half-plane counterexample gives a disk counterexample); (N2) mass spread along $\partial\mathbb D$.
- **(S) Special classes**: polynomials of bounded degree (compactness), bounded valence, real coefficients, compositions $h\circ\omega$
  with $h$ univalent. Univalence enters MS99 only via Koebe distortion, so classes with Koebe-type distortion are candidates.
- **(C) Counterexample search**: must be strongly non-univalent; every circle $|z|=r$ carries a curve $f(re^{it})$ that winds around
  $0$ at least once (argument principle, since $f(0)=0$), so it crosses $\Sigma_\varepsilon$; a counterexample must make these crossings
  where $|f|$ is small (near zeros) or very fast.

## 5. Forbidden / false routes
- **Linear-moment methods alone cannot reach small $\varepsilon$.**
  - The only linear constraint on the angular distribution $\nu_f=(\arg f)_*(|f|\,dA)$ coming from $f(0)=0$ is $\int e^{i\phi}d\nu_f=0$.
  - Inequalities $\|f\|_1\le C\|\operatorname{Re}(e^{i\beta}f)\|_1$ only say $\int|\cos(\phi+\beta)|\,d\nu_f\ge\|\nu_f\|/C$.
  - The balanced measure uniform on the three arcs $[\frac\pi6,\frac\pi2]\cup[\frac{5\pi}6,\frac{7\pi}6]\cup[\frac{3\pi}2,\frac{11\pi}6]$ satisfies all of
    these with $C=\pi/2\le C_{00}$ and vanishes on $\Sigma_{\pi/6}$. So such methods give nothing for $\varepsilon\le30^\circ$ **[proved]**.
  - By LP, with $C_{00}\ge2.135$ they give nothing below about $70.7^\circ$ **[numerical]** (constructor_A §1.4).
- **$|f|^p$ with $p>1$**: false even for univalent $f$ (MS99 Ex. 4.3). Arguments that would also work for $p>1$ (pure subordination,
  Littlewood-type, convexity in $|f|$) cannot prove the Question.
- **Hardy-space-type (subharmonic-minorant) arguments for $C_0$**: the $H^1$ analogue $\|f\|_{H^1}\le C\|\operatorname{Re}f\|_{L^1(\mathbb T)}$ is
  false. So no proof of $C_0<\infty$ (or of a good bound on it) can use only $\int s\circ f\,dA\ge\pi s(f(0))$ for subharmonic $s$.
- **Circular symmetrization**: does not preserve $L^1_a$ (MS99 Ex. 4.2).
- **"Omitting the sector"**: impossible for $f(0)=0$ (open mapping). In the half-plane model no nonzero $F\in L^1_a(H)$ omits a
  sector (constructor_A §2.1). Counterexamples must *nearly* omit it, in mass.
- **Compactness in the disk**: fails, since counterexample sequences tend to $0$ locally uniformly (MS99 p. 96).
- Numerics are evidence only. A ratio that "stabilises" for polynomials of degree $\le n$ does not prove uniformity in $n$.

## 6. Claims ledger
(Details and proofs in `constructor_A.md`; section numbers refer to that file. Constructor B has not been run.)

| id | statement | tag |
|----|-----------|-----|
| A1 | If $\cos\varepsilon<\frac1{2C_{00}-1}$ then $\delta(\varepsilon)\ge\delta_{\rm lin}(\varepsilon):=\frac{1-(2C_{00}-1)\cos\varepsilon}{2C_{00}(1-\cos\varepsilon)}$, and $\delta(\varepsilon)\ge\max(\frac1{2C_{00}},\frac{|\cos\varepsilon|}{1+|\cos\varepsilon|})$ for $\varepsilon\ge\pi/2$. Direct proof, no extremal dilatations. | [proved] §1.1 |
| A2 | $C_{00}\le g(\alpha):=\frac{2(\alpha+1)\Gamma(\alpha)}{\Gamma(1+\alpha/2)^2}$ for every $\alpha>0$, so $C_{00}\le g(\alpha^*)=5.05422\ldots$ ($\alpha^*=1.14078\ldots$). Also $C_{00}\le16/\pi$ and $C_{00}\le6$ in closed form. | [proved] §1.2 |
| A2' | Explicit range: $\delta(\varepsilon)>0$ for all $\varepsilon>\varepsilon_A:=\arccos\frac1{2g(\alpha^*)-1}=83.697^\circ$ (openings $>167.39^\circ$), with explicit $\delta$; e.g. $\delta(\pi/2)\ge0.0989$. | [proved] §1.3 |
| A3 | The duality route (MS99 + Hu93) gives $\delta(\varepsilon)>0$ for $\varepsilon>\pi/2-\arcsin\frac1{2C_0-1}$ (by A4 this covers every $\varepsilon>84.39^\circ$; OS88 alone gives $\varepsilon>84.91^\circ$). This is the same formula as A1 with $C_0$ in place of $C_{00}$, so A1 supersedes it. | [conditional on Hu93; statement checked in Huang 1994 RIMS Thm 3, proof not seen] §1.5 |
| A4 | $C_0\le\max\{g(0.69),\Phi_{0.69}(0.84)+0.84^{-2}\}<5.6114$. Previously known: $C_0<7$ (Axler). | [proved] §1.2 |
| A5 | $C_{00}\ge\pi/2$ ($f=iz$) and $C_{00}>\pi/2$ (first-order perturbation of $i(z-tz^3)$), both rigorous. $C_{00}\ge2.1353$ (explicit degree-16 polynomial, quadrature). | [proved] / [numerical] §1.6 |
| A6 | Linear-moment cap. A balanced three-arc measure satisfies all directional constraints with $C=\pi/2$, so methods using only $\int f=0$ and $\|f\|_1\le C_{00}\|\operatorname{Re}e^{i\beta}f\|_1$ give nothing for $\varepsilon\le30^\circ$ [proved]. The LP gives nothing below $70.7^\circ$ if $C_{00}\ge2.135$, and nothing below $83.66^\circ$ with $C=5.0543$ [numerical]. | [proved] / [numerical] §1.4 |
| B1 | Half-plane model $H$: $\int_HF=0$ for all $F\in L^1_a(H)$; $\delta(\varepsilon)\le\delta_H(\varepsilon)$ (transplantation); no $F\in L^1_a(H)\setminus\{0\}$ omits a sector. | [proved] §2.1 |
| B2 | Polynomial minima: $\delta_n(30^\circ)\le0.0343$ ($n=96$), $\delta_n(45^\circ)\le0.0774$ ($n=128$), $\delta_{32}(60^\circ)\le0.1690$, $\delta_{24}(90^\circ)\le0.3842$, still decreasing. A power-law decay to 0 is disfavoured. $(\log n)^{-q}$ decay is not excluded at 30°, and fits about 3× worse than a positive limit at 45°. The optimisers are folded, non-univalent, and their valence grows slowly with $n$. Explicit families (spirals, lacunary series, powers of univalent maps, boundary-concentrated maps, random polynomials) never go below $0.084$ (30°) or $0.146$ (45°). | [numerical] §2.3–2.5 |
| C1 | Bounded degree: $\delta_n(\varepsilon)>0$ for each $n$ (compactness), and $\delta_n\downarrow\delta(\varepsilon)$ (density), so uniformity in degree is the full Question. | [proved] §3.1 |
| C2 | Double sectors: $\mu_f(\Sigma_\varepsilon\cup-\Sigma_\varepsilon)\ge\frac{1/C_{00}-\cos\varepsilon}{1-\cos\varepsilon}\|f\|_1$. For real Taylor coefficients the single sectors $\pm i\Sigma_\varepsilon$ get half that. Nontrivial for $\varepsilon>78.59^\circ$. | [proved] §3.2 |
| C3 | Bounded $L^1$-doubling: if $\|f\|_{L^1(\mathbb D)}\le M\|f\|_{L^1(r\mathbb D)}$ then $\mu_f(\Sigma_\varepsilon)\ge\delta(\varepsilon,r,M)\|f\|_1$ (compactness; non-explicit). | [proved] §3.3 |
| C4 | $k$-valent / locally univalent: not proved; the MS99 inputs that need replacing are listed. Numerics: locally univalent $f=\int_0^ze^h$ with $\deg h\le7$ and sampled valence 2–3 (the re-checked 30° map is 2-valent off a set carrying 0.1% of the mass) reach $0.0958$ at 45° and $0.0452$ at 30°. That is far below every univalent family tested ($\ge0.1466$, $\ge0.0846$) and level with degree-25 polynomials, and the ratio still decreases with $\deg h$. | [failed] / [numerical] §3.4–3.5 |
| C5 | Real coefficients, sector around the real axis: real-polynomial minima match the complex ones (within $0.5\%$ at odd degree, at most $1.8\%$ higher at even degree $n\ge12$; 45°, $n\le32$). | [numerical] §3.6 |
| B3 | Half-plane probe of (L): $\delta_{H,21}(45^\circ)\le0.1788$ vs $\delta_{21}(45^\circ)\le0.0989$: at equal complexity the half-plane model is much harder to push down. | [numerical] §4 |

Novelty (constructor_A §5):
- A1's *range* is known in substance (Hu93 + MS99 duality).
- The direct proof, the explicit $\delta$, the constants of A2/A4 (improving $C_0<7$), the explicit range of A2' (best previously
  derivable: $85.59^\circ$), and A6, B1, C2 are NEW AS FAR AS WE CAN TELL.

Smallest missing lemma (constructor_A §4). The half-plane inequality
**(L)** $\mu_F(\Sigma_\varepsilon)\ge c(\varepsilon)\|F\|_{L^1(H)}$ for all $F\in L^1_a(H)$, which is necessary by B1. Sufficiency would
additionally need a gluing argument across boundary scales, as in MS99 §3. Below about $70^\circ$ it must use input that is
nonlinear in $f$ and specific to $p=1$ (A6, MS99 Ex. 4.3).

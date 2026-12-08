# N078 = P067-Q8 — Large and huge deviations of smooth linear statistics of GEF zeros (locked note)

Status: literature verdict STILL OPEN (`catalog/openness/C1_random_zeros.md`, block P067-Q8; `OPEN_STATUS.md` line 77).
Attack launched 2026-12-07. Claim tags: [proved] (with pointer to a written proof; "proved" here means written in full by a
constructor, audit pending), [conditional on X], [numerical], [failed], [to prove], [heuristic].

## 1. Source (verbatim)

F. Nazarov and M. Sodin, *Random complex zeroes and random nodal lines*, Proceedings of the ICM 2010 (Hyderabad), Vol. III,
Hindustan Book Agency, 2010, 1450–1484; arXiv:1003.4237. Section 1.4.4 "Moderate deviations for smooth linear statistics", p. 9 of
the arXiv v1 PDF (TeX source `data/src/P067/ICM2010-final.tex`, lines 544–571):

> **Theorem 1.4** Let $h\in C^2_0$. Then
> $\log \mathbb P \{ rn(r, h) > t \sigma \|\Delta h\|_{L^2} \} =(1+o(1)) \log ( \frac1{\sqrt{2\pi}} \int_t^\infty e^{-x^2/2}\,dx )$
> and [the same for $rn(r,h)<-t\sigma\|\Delta h\|_{L^2}$] as $r\to\infty$, $t>0$, and $t \frac{\log^2 r}{r}\to 0$. Here,
> $\sigma^2 = \frac{\zeta (3)}{16\pi}$.
>
> [...] It is not clear whether the assumption $t \frac{\log^2 r}{r}\to 0$ can be replaced by a more natural one
> $\frac{t}{r} \to 0$. To the best of our knowledge, until now, there have been no results about large or huge deviations for
> smooth linear statistics of random complex zeroes when $t$ is comparable or much larger than $r$.

(Theorem 1.4 is due to Tsirelson, arXiv:0801.1050; detailed proof in arXiv:1909.03238, where footnote 4 notes that $n(r,h)$ must be
read as $n(r,h)-\mathbb E n(r,h)$.)

## 2. Precise statement, notation, fixed interpretation

- $F(z)=\sum_{n\ge0}\zeta_n z^n/\sqrt{n!}$, $\zeta_n$ i.i.d. standard complex Gaussian (density $\pi^{-1}e^{-|w|^2}$,
  $\mathbb E|\zeta|^2=1$, $\mathbb E\zeta^2=0$). $\mathbb E F(z)\overline{F(w)}=e^{z\bar w}$. Zero set $\mathcal Z$ (a.s. simple).
- $\hat F(z)=F(z)e^{-|z|^2/2}$; $u(z)=\log|\hat F(z)|$. For each $z$, $|\hat F(z)|^2\sim\mathrm{Exp}(1)$, so
  $\mathbb E u(z)=-\gamma/2$ and $\mathbb E|\hat F(z)|^{\theta}=\Gamma(1+\theta/2)$ ($\theta>-2$).
- Test function: $h\in C^2_0(\mathbb C)$ real, $h\not\equiv0$. $n(r,h)=\sum_{a\in\mathcal Z}h(a/r)$,
  $\mathbb E n(r,h)=\frac{r^2}{\pi}\int h\,dm$, $\bar n(r,h)=n(r,h)-\mathbb E n(r,h)$.
  $\operatorname{Var}\bar n(r,h)=(\sigma^2+o(1))\|\Delta h\|_2^2\,r^{-2}$, $\sigma^2=\zeta(3)/(16\pi)$.
- Constants of $h$: $A_+=\max(-\Delta h)$, $A_-=\max(\Delta h)$, $\|\Delta h\|_\infty=\max(A_+,A_-)$. Both $A_\pm>0$
  (because $\int\Delta h=0$ and $\Delta h\not\equiv0$).
- Exact identity (Green's formula, $\int\Delta h=0$):
  $$2\pi r^2\,\bar n(r,h)=\int_{\mathbb C}\Delta h(z/r)\,\bigl(u(z)+\tfrac{\gamma}{2}\bigr)\,dm(z).$$
- **Fixed normalization of the deviation event.** The task writes $\{r|\bar n(r,h)|>t\}$; the survey writes
  $\{\pm r\bar n(r,h)>t\sigma\|\Delta h\|_2\}$. These differ by the constant factor $\sigma\|\Delta h\|_2$ in $t$, irrelevant for
  orders. We fix $\lambda:=t/r$ and study
  $$P_\pm(r,\lambda):=\mathbb P\{\pm\bar n(r,h)>\lambda\},\qquad \mathbb P\{r|\bar n(r,h)|>t\}=P_+(r,t/r)+P_-(r,t/r).$$
  Large deviations: $t\asymp r$, i.e. $\lambda$ fixed. Huge deviations: $t/r\to\infty$, i.e. $\lambda\to\infty$; split further into
  $1\ll\lambda\ll r^2$ ($r\ll t\ll r^3$), $\lambda\asymp r^2$ (macroscopic, $t\asymp r^3$), $\lambda\gg r^2$ (overcrowding).
- Ambiguity: "order" is read as the order of $-\log P$ up to constants depending on $h$ and on $t/r$; "rate function" as
  $\lim r^{-2}(-\log P_\pm(r,\lambda))$ for fixed $\lambda$, and the limit of $-\log P_\pm/(r^2\lambda)$ in the huge regime.

## 3. Known results (exact exponents, citations; verified ones marked)

- Tsirelson (ICM Thm 1.4; arXiv:0801.1050, arXiv:1909.03238 eq. (1.6)): $\log\mathbb P\{\pm r\bar n>t\sigma\|\Delta h\|_2\}
  =-(\frac12+o(1))t^2$ for $t\to\infty$, $t\log^2r/r\to0$. Verified in the ICM TeX. In our units: $-\log P_\pm(r,\lambda)\sim
  \frac{r^2\lambda^2}{2\sigma^2\|\Delta h\|_2^2}$ for $\lambda\log^2 r\to0$, $r\lambda\to\infty$.
- Sodin, Math. Res. Lett. 7 (2000), Theorem 3 (arXiv:math/0007030, verified in the arXiv text): for $\phi\in C^\infty_0$,
  $\mathbb P\{\int\phi\,(dn-\mathbb E dn)\ge\lambda\}\le3e^{-2\pi\lambda/\|\Delta\phi\|_{L^1}}$. Scale invariant, so
  $P_\pm(r,\lambda)\le3e^{-2\pi\lambda/\|\Delta h\|_1}$: exponent linear in $\lambda$, no gain in $r$.
- Ghosh–Nishry, CPAM 72 (2019), arXiv:1609.00084 (verified in the arXiv text): Theorem 3 (conditional on the hole $\{n(r)=0\}$) and
  Theorem 8 (conditional on $\{n(r)\le pr^2\}$, $p\in[0,1)$, or $\{n(r)\ge pr^2\}$, $p>1$; **$p=1$ is excluded**):
  $\mathbb P_{\cdot}[|n(\varphi;r)-r^2\int\varphi\,d\mu_{Z_p}|\ge\lambda]\le\exp(-\frac{C_p}{\|\nabla\varphi\|_2^2}\lambda^2
  +C_\varphi r^2\log^2r)$ for $\lambda\in(0,C'r^2)$. Nontrivial only for $\lambda\gg r\log r$; conditional; no lower bound.
  GN Theorem 6: $\mathbb P\{n(r)=pr^2\}=\exp(-Z_pr^4+O(r^2\log^2r))$, $p\ne1$.
- Indicator statistics (not smooth; do not transfer): JLM law (Nazarov–Sodin–Volberg, CMP 284 (2008); ICM Thm 1.3), hole
  probability $e^{-cr^4}$ (Sodin–Tsirelson III, Israel J. Math. 147 (2005)), $\log\mathbb P\{n(r)=0\}=-\frac{e^2}{4}r^4(1+o(1))$
  (Nishry; the ICM prints $\frac{3e^2}{4}$, a misprint), overcrowding $\log\mathbb P\{n(r)>r^\alpha\}=-(\frac\alpha2-1+o(1))
  r^{2\alpha}\log r$, $\alpha>2$ (Krishnapur, J. Stat. Phys. 124 (2006)).
- The task mentions "Nazarov–Sodin–Volovelsky moderate deviations": no such paper was found in the sources available here; the
  moderate-deviation result for smooth statistics is Tsirelson's, the JLM paper is Nazarov–Sodin–**Volberg**. [not verified]
- Tools used below (standard): covariance $\mathrm{Cov}(u(z),u(w))=\frac14\mathrm{Li}_2(e^{-|z-w|^2})$; translation invariance
  $F_{z_0}(z)=F(z+z_0)e^{-z\bar z_0-|z_0|^2/2}\overset d=F$, $|\hat F_{z_0}(z)|=|\hat F(z+z_0)|$; Seip–Wallstén (1992): a uniformly
  discrete set is interpolating for the Fock space with weight $e^{-|z|^2}$ iff its upper density is $<1/\pi$.

## 4. Case split / sub-questions

- (A) $t\asymp r$ (fixed $\lambda$): is $-\log P_\pm(r,\lambda)\asymp r^2$? Rate function $J_\pm(\lambda)=\lim r^{-2}
  (-\log P_\pm)$: existence and value.
- (B) $r\ll t\ll r^3$: order and constant of $-\log P_\pm$. Heuristic (linearized Zeitouni–Zelditch functional: suppressing
  $\log|\hat F|$ by $s$ on area $S$ costs $\approx 2sS/\pi$): $-\log P_\pm\sim\frac{4r^2\lambda}{A_\pm}=\frac{4rt}{A_\pm}$.
- (C) $t\asymp r^3$: order $r^4$. (D) $t\gg r^3$: overcrowding, expected $\asymp\lambda^2\log(\lambda/r^2)$ (Krishnapur-type);
  impossible for the lower tail if $h\ge0$ and $\lambda\ge\frac{r^2}{\pi}\int h$.
- (E) by-products: cumulant generating function $\Lambda_r(\theta)=\log\mathbb Ee^{\theta r^2\bar n(r,h)}$ at scale $r^2$;
  necessity of $t/r\to0$ in Tsirelson's Gaussian asymptotics (link with N077 = P067-Q7).

## 5. Forbidden / false routes

- Transferring JLM exponents of $n(r)$ (indicator, fluctuations $\sqrt r$) to smooth $h$ (fluctuations $1/r$).
- Perturbed-lattice heuristics ($\mathcal S$): smooth statistics of $\mathcal S$ have variance $\asymp\|\nabla h\|_2^2$, not $r^{-2}$.
- GN's conditional inequality at "$p=1$": not proved there, and even if true its error $r^2\log^2r$ swamps $\lambda\lesssim r\log r$
  and its main term $\lambda^2$ is far below the (expected) $r^2\lambda$ for $\lambda\ll r^2$.
- Gaussian concentration for $\int\Delta h\log|\hat F|$ as a Lipschitz functional: false, the gradient is unbounded (deep wells).
- Expecting $\log\mathbb Ee^{\theta r^2\bar n}=O(r^2)$ for all $\theta$: false for $\theta>4/A_+$ (see C5).
- Comparing $\log|F|$ with $\log|F^{\rm loc}|$ pointwise for decoupling: $\log$ is not Lipschitz near zeros; avoided below by
  Jensen over a lattice cell plus the joint Gaussian density at lattice points.

## 6. Claims ledger

| id | claim | tag | pointer |
|---|---|---|---|
| C0 | identity $2\pi r^2\bar n(r,h)=\int\Delta h(z/r)(u+\frac\gamma2)\,dm$ | standard | constructor_A §1 |
| C1 | Upper bound: for $L^2\ge3.17$ (elementary) or $L^2>\pi$ (Seip–Wallstén), $0<\theta<\frac{2}{L^2A_+}$, all $r>0$, $\lambda$: $\log P_+(r,\lambda)\le-2\pi\theta r^2\lambda+C(h,L,\theta)(r+1)^2$; hence $\liminf\frac{-\log P_+}{r^2\lambda}\ge\frac{4}{A_+}$ as $\lambda\to\infty$ uniformly in $r\ge1$ | [proved] (audit pending); sharp slope [conditional on Seip–Wallstén], elementary slope $\frac{4\pi}{3.17A_+}$ | constructor_A Thm 2.4, Cor 2.5 |
| C2 | Fixed $\lambda>0$: $-\log P_\pm(r,\lambda)\ge c(\lambda,h)r^2$, $c(\lambda)\gtrsim\lambda^2/\log(e/\lambda)$ ($\lambda\le1$) | [proved] (audit pending) | constructor_A Cor 2.6 |
| C3 | Lower bound (well construction): for each $\lambda>0$, $\limsup_r r^{-2}(-\log P_+(r,\lambda))\le\frac{4\lambda}{A_+}$; and $-\log P_+\le(\frac4{A_+}+\delta)r^2\lambda$ for $\lambda_0(\delta)\le\lambda\le c_0(\delta)r^2$, $r\ge r_0$ | [proved] (audit pending; uses Kolmogorov–Rozanov) | constructor_A Prop 3.4, Cor 3.5, 3.6 |
| C4 | Consequences: (A) $\log P\{r|\bar n|>t\}\asymp-r^2$ for $t\asymp r$; (B) $\log P\{\pm r\bar n>t\}=-(1+o(1))\frac{4rt}{A_\pm}$ for $r\ll t\ll r^3$, so $\log P\{r|\bar n|>t\}=-(1+o(1))\frac{4rt}{\|\Delta h\|_\infty}$ | (A) [proved]; (B) [conditional on Seip–Wallstén] for the sharp constant, [proved] within factor $0.991$ (audit pending) | constructor_A Thm 4.1, 4.2 |
| C5 | $\Lambda_r(\theta)=O(r^2)$ for $0\le\theta<4/A_+$ and $\Lambda_r(\theta)\ge cr^4$ for $\theta>4/A_+$ | [proved] for $\theta<\frac{4\pi}{3.17A_+}$ and for $\theta>\frac4{A_+}$; full range [conditional on Seip–Wallstén] | constructor_A Prop 4.3 |
| C6 | Tsirelson's Gaussian asymptotics fail for $t=Kr$ once $K>8\sigma\|\Delta h\|_2/A_+$ (survey normalization) | [proved] (audit pending) | constructor_A Cor 4.4 |
| C7 | MDP-range upper bound $\log P_\pm\le-c\,t^2/\log(Cr/t)$ for $1\le t\le r$ | [proved] (audit pending) | constructor_A Cor 2.6(2) |
| C8 | Exact rate function $J_\pm(\lambda)$ for fixed $\lambda$; removal of $\log(1/\lambda)$ for small $\lambda$; regimes (C) with large constant and (D) sharp | open (upper bound on probabilities in (D) [conditional on Krishnapur], constructor_A Rem 4.5) | constructor_A §5 |
| C9 | Gaussian tilt: $\limsup_r r^{-2}(-\log P_\pm(r,\lambda))\le\frac{8.21\lambda^2}{A_{\pm,\eta}^2\eta^2}$ for $0<\lambda\le0.04A_{\pm,\eta}\eta^2$ (added during construction) | [proved] (audit pending) | constructor_A Prop 3.8, Cor 3.9 |

## Fixes after the hostile audit (2026-12-07 09:54 PT)
- F1: Lemma 2.3(2) is the Seip / Seip–Wallstén interpolation theorem (J. Reine Angew. Math. 429 (1992) 91–106, 107–113): Γ is a set of
  interpolation for F²_α iff Γ is uniformly discrete and D⁺(Γ) < α/π; for y + Lℤ² in F²_1 the hypothesis is L² > π. The restriction map is
  bounded by the Gershgorin upper bound. Tag: "cited theorem; hypotheses verified" (coordinator's policy), so the sharp constants 4/A_± are
  unconditional.
- F2 (cosmetic): in Lemma 2.1, for y outside a countable set no point of y + Lℤ² is a zero of F.
- F3: in Theorem 4.1 both κ → ∞ limits use Lemma 2.3(2); with Gershgorin only, 4π/(3.17A_±) ≤ liminf c_±(κ)/κ ≤ limsup C_±(κ)/κ ≤ 4/A_±.
- F4: the t-unit summary of Corollary 2.6 (1 ≤ t ≤ r) holds with h-dependent constants c′, C′ ≥ e and r ≥ r₂(h), via monotonicity in λ.
- The blind statement G3 ("all θ < 4/A₊") should read 0 < θ < 4/A₊, as in Proposition 4.3.


## Second pass (2026-12-08): verdict
Constructor B (`constructor_B.md`): Theorem B1, Corollaries B2, B3 VERIFIED (hostile audit B + blind reconstruction B); Theorem B4 and Lemma U hostile only.
Credit Krishnapur (upper half of B2; all of B2 for h ≥ 0) and Ghosh–Nishry 2019 (large-c asymptotics of B3). See `AUDIT.md`, second pass.

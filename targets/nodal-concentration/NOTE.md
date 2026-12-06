# Target nodal-concentration — the power of ε in the exponential concentration of N(f_n)/n² (P040-Q1 = P067-Q15)

Status: literature verdict STILL OPEN (catalog/openness/C2_nodal.md, block "P040-Q1 / P067-Q15"). Locked note (note-writer =
constructor A, first pass, 2026-12-06). Claim tags: [proved], [conditional on X], [numerical], [failed], [to prove], [open].

## 1. Source (verbatim)
F. Nazarov, M. Sodin, *On the number of nodal domains of random spherical harmonics*, Amer. J. Math. 131 (2009) 1337–1357;
arXiv:0706.2409, §1, Theorem 1.1 and Remark 1.2, p. 2 (TeX `data/src/P040/main.tex`, lines 138–157):

> **Theorem 1.1.** There exists a constant $a>0$ such that, for every $\varepsilon>0$, we have
> $\mathbb P\{|N(f)/n^2-a|>\varepsilon\}\le C(\varepsilon)e^{-c(\varepsilon)n}$ where $c(\varepsilon)$ and $C(\varepsilon)$ are some positive constants depending on $\varepsilon$ only.
>
> **Remark 1.2 (Sharpness of Theorem 1.1).** The exponential decay in $n$ in Theorem 1.1 cannot be improved: in Section 6 we show
> that, given a positive and arbitrarily small $\kappa$, $\mathbb P\{N(f)<\kappa n^2\}\ge e^{-C(\kappa)n}$. On the other hand, our proof of
> Theorem 1.1 gives a very small value $c(\epsilon)\gtrsim\epsilon^{15}$ and it would be nice to reduce the power $15$ of $\epsilon$ to something more reasonable.

Restated in F. Nazarov, M. Sodin, *Random complex zeroes and random nodal lines*, Proc. ICM 2010, Vol. III, 1450–1484;
arXiv:1003.4237, §5.4, p. 25 (TeX `data/src/P067/ICM2010-final.tex`): "our proof of Theorem 5.7 gives a very small value
$c(\epsilon)\simeq\epsilon^{15}$ and it would be nice to reduce the power 15 of $\epsilon$ to something more reasonable."

## 2. Precise statement(s)
Notation (as in NS 2009). $\mathcal H_n$ = real spherical harmonics of degree $n$ on $\mathbb S^2$, $\dim=2n+1$; $\sigma$ = area measure with
$\sigma(\mathbb S^2)=1$; $\|\cdot\|=L^2(\sigma)$. $f=\sum_{k}\xi_kY_k$, $\{Y_k\}$ orthonormal basis, $\xi_k$ i.i.d. $N(0,\frac1{2n+1})$, so $\mathbb E\|f\|^2=1$,
$\mathbb Ef(x)^2=1$, $\mathbb E|\nabla f(x)|^2=n(n+1)$. $N(f)$ = number of connected components of $Z(f)=f^{-1}(0)$ (a.s. a finite disjoint
union of smooth closed curves; number of nodal domains $=N(f)+1$). $a_n$ = a median of $N(f)/n^2$; $a=\lim a_n=\lim\mathbb EN(f)/n^2$.

Fixed interpretation. "$c(\varepsilon)\gtrsim\varepsilon^{p}$" means: there are absolute $c_0,\varepsilon_0>0$ such that Theorem 1.1 holds with
$c(\varepsilon)=c_0\varepsilon^{p}$ for $0<\varepsilon<\varepsilon_0$ (with some $C(\varepsilon)<\infty$). Concentration around $a$ and around the median $a_n$
are equivalent for the exponent ($|a_n-a|<\varepsilon/2$ for $n\ge n_0(\varepsilon)$; small $n$ go into $C(\varepsilon)$). Logarithmic factors are
recorded: "$p+o(1)$" means $c(\varepsilon)\ge c_0\varepsilon^{p}/\log^{k}(e/\varepsilon)$.

We attack:
- (T1) [main] Prove Theorem 1.1 with $c(\varepsilon)\ge c_0\varepsilon^{p}$ for an explicit $p<15$, by tracking every loss in the NS proof (§4).
- (T2) [stretch] $p=3+o(1)$, the natural limit of the NS method (one-sided stability + Lévy concentration); isolate the missing lemma.
- (T3) [context, not attacked] The true order of $c(\varepsilon)$ (heuristically $c(\varepsilon)\lesssim\sqrt\varepsilon$ for the lower tail, see §5).

## 3. Known results (exact exponents; verified in sources where marked)
- NS 2009 (verified, TeX §4.3 "Tuning the parameters"): constraints $\rho^2\ll\varepsilon\alpha^2R^{-2}$, $\alpha\ll R\beta$, $\delta R^2\ll\varepsilon$,
  $R\gg\varepsilon^{-1}$, and $(\alpha+\beta\gamma+\delta^{-1/2}(\gamma^2+\tau))(\beta+\delta^{-1/2}(\gamma+\tau))^2\ll\delta\gamma^2$; choice $R\simeq\varepsilon^{-1}$,
  $\delta\simeq\varepsilon^3$, $\rho^2\simeq\alpha^2\varepsilon^3$, $\beta\simeq\varepsilon\alpha$, $\gamma^2\simeq\varepsilon^{15/2}$; result $c(\varepsilon)\simeq\varepsilon^{15}$ ("the proof we presented gives
  $c(\epsilon)\simeq\epsilon^{15}$"). Lower-tail sharpness in $n$: $\mathbb P\{N<\kappa n^2\}\ge e^{-C(\kappa)n}$ (§6, zonal harmonic).
- Rozenshein, IMRN 2017: the NS method for arithmetic random waves; no better $\varepsilon$-dependence (per openness block).
- L. Priya, Ann. IHP Probab. Stat. (2026), arXiv:2012.10302: local concentration with exponent $\varepsilon^{15.625}$; a union bound
  "recovers Result 1 (with ε^{16} in the exponent instead of ε^{15} as in Result 1)" (quoted in the openness block).
- Openness block (Dec 6, 2026): 204 citing works of P040 scanned, no improvement of the power; best known $p=15$.
- Project result (verified, `paper/nodal-variance/`): $\operatorname{Var}N(f_n)\le Cn^{7/2}$ (independent of concentration). Any exponent $p$
  gives only $\operatorname{Var}N\lesssim n^{4-2/p}$, which beats $n^{7/2}$ only if $p<4$.

## 4. Case split / where the powers of ε are lost in NS (each item = one independent improvement)
- (L1) Large components: $R\gg\varepsilon^{-1}$ (length bound). Unavoidable in the counting, but enters only through multiplicity (L3).
- (L2) Stability on whole disks of radius $3R/n$ (requires $\alpha/\beta<R$); can be replaced by a *local* stability lemma on
  $1/n$-neighbourhoods of each component (no disk structure, no condition on large components).
- (L3) Multiplicity: one bad disk is charged with all $\lesssim R^2$ components near it. With a dyadic diameter split this gives
  "θn² bad $1/n$-disks destroy $\lesssim\theta^{1/3}n^2$ components" (same order as NS). This forces bad fraction $\theta\lesssim\varepsilon^3$.
  **Main bottleneck.** O(1) multiplicity would allow $\theta\simeq\varepsilon$.
- (L4) Exceptional set: NS bound the Hessian on a δ-fraction of disks by $\delta^{-1/2}n^2$ (L²-counting), which forces $\alpha\ll\delta^2$.
  Lipschitz-Gaussian concentration of a local-amplitude functional gives the Hessian bound $K n^2$ with $K\simeq\sqrt{\log(1/\delta)}$,
  hence $\alpha\simeq\delta/\log(1/\delta)$ and exceptional exponent $\tau^2\simeq\delta^3/\log^2(1/\delta)$.
- (L5) Perturbation step: $\#\{\text{disks with }\max|g|\ge\alpha\}\lesssim\rho^2n^2/\alpha^2$ (mean value inequality) — sharp for adversarial $g$.
- Bookkeeping target: (L2)+(L4) with (L3) as is give $\delta\simeq\varepsilon^3$, $\alpha\simeq\varepsilon^3/\log$, $\rho^2\simeq\varepsilon^3\alpha^2$, i.e. $p=9+o(1)$.
  (L3) with O(1)·log multiplicity would give $p=3+o(1)$.

## 5. Forbidden / false routes
- Union bounds over configurations of near-degenerate points: $f$ has only $2n+1$ degrees of freedom while there are $\asymp n^2$ cells;
  the number of configurations is $e^{cn^2}$. Exceptional sets must be handled by concentration (Lévy / Lipschitz functionals).
- The one-sided route (stability outside $E$ + Lévy) cannot beat $p=3$: a typical $f$ has $\asymp vn^2$ saddles/extrema with $|$value$|\le v$;
  a perturbation equal to $\approx v$ on a $1/n$-disk around each of them, for all $v\le\varepsilon$, has $\|g\|^2\approx\int_0^\varepsilon v^2dv\simeq\varepsilon^3$
  and can destroy $\asymp\varepsilon n^2$ components; so the stability radius satisfies $\rho^2\lesssim\varepsilon^3$ [heuristic, not proved].
- The Lévy step for an exceptional set defined by "≥ δn² near-degenerate disks" cannot give more than $e^{-c\delta^3 n}$: an $L^2$
  perturbation of size $\delta^{3/2}$ can remove all of them (size $\approx\delta$ on each of the $\delta n^2$ disks) [heuristic].
- No deterministic O(1) bound is available for the number of components meeting a $1/n$-disk; the deterministic bound is
  $C L^2$ (components of diameter $\le L/n$, Faber–Krahn) plus large components. Multiplicity control must be probabilistic.
- Lower limit on any method (heuristic from the openness block, not proved): forcing $f\approx\xi_0Y_0$ (zonal) on a cap of radius
  $\delta$ costs $\approx e^{-C\delta n}$ and lowers $N/n^2$ by $\asymp\delta^2$, suggesting $c(\varepsilon)\lesssim\sqrt\varepsilon$ for the lower tail.

## 6. Claims ledger (first pass; details and proofs in `constructor_A.md`)
Status after constructor A, pass 1: full proofs written for C1–C7, **not yet audited** ("claimed" below; not [proved] until audit).
- C1 [claimed, audit pending — A §3, Lemma 2] Local stability lemma: components of $Z(f)$ whose $\mu/\nu$-neighbourhood contains no point
  with $|f|\le\mu,|\nabla f|\le\nu$ and on which $|g|<\mu$ generate distinct components of $Z(f+g)$.
- C2 [claimed, audit pending — A §4, Lemma 3] Counting lemma: components meeting the $2/n$-neighbourhood of $m=\theta n^2$ points number $\le C\theta^{1/3}n^2$.
- C3 [claimed, audit pending — A §5, Prop. 5] Exceptional set: $\mathbb P\{\#\text{(α,α)-near-degenerate }1/n\text{-disks}\ge\delta n^2\}\le 3\exp(-c\delta^3n/\log^2(e/\delta))$ for $\alpha=c\delta/\log(e/\delta)$.
- C4 [claimed, audit pending — A §6] **Theorem A:** Theorem 1.1 holds with $c(\varepsilon)\ge c_0\varepsilon^{9}/\log^{2}(e/\varepsilon)$ (power $15\to9+o(1)$).
- C5 [claimed, audit pending — A §7, Lemma 7, Lemma J, Lemmas 8–10, Prop. 11] Multiplicity lemma: outside probability $3e^{-c_m\theta^{3+6/m}n}$, every set of
  $\theta n^2$ net cells meets $\le C_m\theta\log(e/\theta)n^2$ nodal components (local Bezout bound via Jensen + small-ball estimate + Lévy).
- C6 [claimed, audit pending — A §7, Theorem C] **Theorem C:** for every $\gamma>0$, Theorem 1.1 holds with $c(\varepsilon)=c_\gamma\varepsilon^{3+\gamma}$ (power $15\to3+\gamma$).
- C7 [claimed, audit pending, given C6 — A §7, Cor. 13] $\operatorname{Var}N(f_n)\le C_\gamma n^{10/3+\gamma}$ (improves the project's $n^{7/2}$).
- C8 [heuristic — A §8] Power 3 is the limit of the one-sided (NS-type) route; going below needs a two-sided argument.
- C9 [numerical — A §9] Typical local multiplicity: no disk $D(z,2/n)$ met $\ge4$ components in $1.6\cdot10^6$ samples ($n\le120$).

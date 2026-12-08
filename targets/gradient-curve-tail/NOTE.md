# Target gradient-curve-tail — tail of the length of the gradient curve to the sink (NSV Question 12.2)

Locked note. Claim tags: [proved] (pointer to written proof), [conditional on X], [numerical] (evidence only), [heuristic],
[failed], [to prove]. Created 2026-12-06 by note-writer/constructor A. Openness: `catalog/openness/C1_random_zeros.md`, block
P037-Q2 (STILL OPEN; no later paper studies $\ell_z$). Catalogue: `catalog/papers/P037.md`, P037-Q2.

## 1. Source (verbatim)
F. Nazarov, M. Sodin, A. Volberg, *Transportation to random zeroes by the gradient flow*, Geom. Funct. Anal. 17 (2007) 887–935,
arXiv:math/0510654 (v3), §12.2 "Length of the gradient curve and the travel time", Question 12.2 (PDF p. 51 = printed p. 49;
TeX `data/src/P037/section12.tex` lines 17–26):

> Given $z$, consider the gradient curve $\Gamma_z$ that passes through the point $z$. Let $\ell_z$ be the length of the part of
> the curve $\Gamma_z$ that starts at $z$ and terminates at $a_z$.
>
> **Question 12.2** Find the order of decay of the tails $\Pr\{\ell_z>R\}$ as $R\to\infty$.

The same paragraph states (no proof given): since $\operatorname{div}\nabla U=-2$ off the zeros, "one can show using Liouville's
theorem that this probability [$\Pr\{\tau_z>t\}$, $\tau_z$ = travel time to the sink] equals $e^{-2t}$", and $dl/d\tau=|\nabla U|$.

**Numbering (checked in `data/pdf/P037.txt`; theorems share the equation counter).** Def 1.1 basin; Thm 1.2 partition (basins
bounded by finitely many smooth gradient curves, area $\pi$); Thm 1.3 diameter of the basin; Thm 1.4 long gradient curve;
Thm 1.5 distance to the sink ($e^{-R^{8/5}}$); Thm 1.6 core; Thm 1.7 modified basins; Lemma 4.1, Theorem 4.3 (curves in
sublevel sets); Prop 8.2 (length and area estimate); §8.2 upper bound of Thm 1.5; Lemmas 9.1, 9.3, 9.5, 9.7 (lower bounds).
The catalogue entry P037-Q2 cites the distance theorem as "Thm 1.4"; the correct number is **Thm 1.5**.

## 2. Setting and precise statement
- $f(z)=\sum_{k\ge0}\xi_kz^k/\sqrt{k!}$ (GEF), $U=\log|f|-\frac12|z|^2$, $\nabla U=\overline{f'/f}-z$, gradient curves of
  $\dot Z=-\nabla U(Z)$ (descending), basins $B(a)$. Notation, a.s. structure ($\mathcal P$, $\mathcal P_0$), translations
  $T_wf(z)=f(z+w)e^{-z\bar w-|w|^2/2}$ ($U_{T_wf}=U_f(\cdot+w)$, $T_w$ preserves the law), measurability and the mass transport
  principle as in `paper/gef-basins/main.tex` (§2, §6: Lemma meas, Lemma mtp, Prop palm: the law of $T_{a_0}f$ is the Palm law of
  the zeros).
- For $z$ in a basin, $\ell_z$ = arclength of $\Gamma_z$ from $z$ to $a_z$; $\tau_z$ = travel time. A.s. every fixed $z$ lies in a
  basin (NSV §1), $\ell_z(f)=\ell_0(T_zf)$, so the law of $\ell_z$ does not depend on $z$; work with $\ell_0$.
- **Precise statement to attack.** Determine $\Lambda(R):=-\log\mathbb P(\ell_0>R)$ up to constants (or at least its exponent
  $\kappa=\lim\log\Lambda(R)/\log R$, if it exists). Sub-goals: (U) upper bounds $\mathbb P(\ell_0>R)\le Ce^{-cR^{\kappa_1}}$;
  (L) lower bounds $\mathbb P(\ell_0>R)\ge ce^{-CR^{\kappa_2}}$; any improvement of the trivial window below.
- Ambiguity: none of substance ($>R$ vs $\ge R$ immaterial; "order of decay" read as the exponent, ideally with constants).

## 3. Known inputs (exact forms)
- Trivially $\ell_z\ge|z-a_z|$, so by NSV Thm 1.5: $\mathbb P(\ell_z>R)\ge ce^{-CR^{8/5}}$, $R\ge1$. Nothing else is known
  (openness block: no paper studies $\ell_z$).
- NSV Thm 1.3: $ce^{-CR(\log R)^{3/2}}\le\mathbb P(\operatorname{diam}B_z>R)\le Ce^{-cR(\log R)^{3/2}}$. Thm 1.4: a gradient
  curve joining $\partial Q(0,R)$, $\partial Q(0,2R)$ has probability $\le Ce^{-cR(\log R)^{3/2}}$.
- NSV Thm 4.3: for $\beta>0$, $\rho$ large, $\log^2\rho\le M\le\rho^2$: $\mathbb P(\exists$ curve $\gamma\subset\rho^4\mathbb D$,
  $\operatorname{diam}\gamma\ge\beta\rho$, $\max_\gamma U<-M)\le e^{-c\rho M^{3/2}}$. Lemma 4.1: $\mathbb P(\max_{|z|\le\rho}U>M)\le C\rho^2e^{-ce^{2M}}$.
- NSV Prop 8.2 (length–area): along $\Gamma(\theta)$ parametrised by length from the sink, the angular area density satisfies
  $S(l)\le S(l_0)\exp(-2(l-l_0)^2/(U(z_l)-U(z_{l_0})))$.
- **Structure of the NSV upper bound for Thm 1.5 (§8.2), relevant here:** with $p$ the first point of $\Gamma_0$ where $U=-R^\delta$:
  either the *length* from $0$ to $p$ is $\ge R$ ("tentacle", cost $e^{-cR^{2-\delta}}$, a genuine length estimate), or the part of
  $\Gamma_0$ below level $-R^\delta$ joins $\{|z|=R\}$ to $\{|z|=2R\}$ (Thm 4.3, cost $e^{-cR^{1+3\delta/2}}$, a *diameter* estimate).
  Only the second step fails for lengths.
- NSV §9 lower-bound mechanism: a ridge along $|z|=R$ from $F=z^ne^{zR^{\delta-1}-R^\delta}/\sqrt{n!}$, $n=R^2$ (Lemmas 9.3, 9.5, 9.7).
- Project tools: robust configurations certified over $\varepsilon$-balls, Gaussian ball probabilities by coefficient pinning
  (`paper/basin-tails/main.tex` Lemma 4.1; NSV Lemmas 9.1, 9.5), zero-disk / trap lemmas (`paper/gef-basins` §8).

## 4. Case split / sub-questions
- (U1) Exponent 1 upper bound from the travel-time law + Cauchy–Schwarz $\ell^2\le\tau\,\Delta U$ + Palm tail of the depth of the
  sink. Tractable.
- (U2) Exponent $>1$: by the NSV §8.2 decomposition it suffices to bound the length of gradient curves inside deep sublevel sets
  $\{U<-M\}$; Thm 4.3 controls only their diameter. Needs a new "sublevel length–area" estimate. Hard.
- (L1) Exponent $<8/5$ lower bound: long curves need not be far from the sink; a crest packed into a disc (Archimedean spiral)
  heuristically costs $e^{-CR^{3/2}}$, beating the straight NSV ridge ($e^{-CR^{8/5}}$). Requires a robust spiral configuration.
- Heuristic target: $\Lambda(R)=R^{3/2+o(1)}$.

## 5. Forbidden / false routes
- "$\ell_z\asymp|z-a_z|$, so the answer is $8/5$": unsupported. The NSV proof controls only the diameter of the deep part of
  $\Gamma_0$; winding curves are not excluded, and the spiral heuristic (constructor A §5) suggests the length tail is heavier.
- Cauchy–Schwarz with the full drop of $U$ down to the sink alone cannot beat exponent 1: near-double zeros make deep sinks cheap
  (Palm probability $\asymp e^{-2K}$ of depth $K$) without creating length.
- "Good events" with $|\nabla U|\le G$ off fixed-radius discs fail with only polynomially small probability (close pairs of zeros).
- Deterministic Crofton/turning bounds do not bound lengths of gradient curves of $U$ by local complexity alone (spiralling is
  possible for gradient fields away from critical points).
- Numerics never count as proof.

## 6. Claims ledger
- T [proved, constructor_A Lemma 2.2] $\mathbb P(\tau_0>t)=e^{-2t}$ (NSV assert it without proof).
- U1 [proved, constructor_A Thm 1] $\mathbb P(\ell_0>R)\le CRe^{-2R}$.
- L1 [conditional on Lemma RS, constructor_A Cor 5.3] $\mathbb P(\ell_0>R)\ge e^{-CR^{3/2}(\log R)^{1/4}}$ via a robust spiral.
- U2 [conditional on Lemma SL, constructor_A Cor 3.1] $\mathbb P(\ell_0>R)\le e^{-cR^{3/2}(\log R)^{-C}}$.
- Q (open) the order of $\Lambda(R)$; proved window: $2R-\log R-C\le\Lambda(R)\le CR^{8/5}$.

## 7. Ledger updates
- 2026-12-06 (constructor A, `constructor_A.md`):
  - T [proved] Lemma 2.2: $\mathbb P(\tau_z>t)=e^{-2t}$, via Liouville in each basin and the mass transport principle.
  - U1 [proved] Theorem 1: $\mathbb P(\ell_z>R)\le CRe^{-2R}$ ($C\le1.1\cdot10^5$). Inputs: the travel-time law, Cauchy–Schwarz
    $\ell^2\le\tau\Delta U$, a terminal cone disc at the sink, and a Palm tail $\le14620e^{-2K}$ for its depth (Kac–Rice Palm formula,
    Lemma 2.5). Window: $2R-\log R-C\le\Lambda(R)\le CR^{8/5}$.
  - [proved] Prop. 3: reduction of better upper bounds to winding arcs in deep sublevel sets (Lemma SL).
  - [proved] Lemma 5.1 / Prop. 5.2: tentacle lemma for curved strips, in flux form; robust strip conditions give a lower bound.
  - L1 [conditional on Lemma RS] Cor. 5.3: $\Lambda(R)\le CR^{3/2}(\log R)^{1/4}<R^{8/5}$ via an explicit coherent-state Archimedean
    spiral crest. RS is deterministic: uniform stationary-phase asymptotics for one explicit entire function, plus routine
    perturbation bounds. [numerical] RS checked at arm lengths 286, 679 and 1229 (0/240 violations; worst-case perturbation below
    1/7 of the margin).
  - [conditional on Lemma SL] $\Lambda(R)\ge cR^{3/2}(\log R)^{-C}$. [heuristic] Conjecture: $\Lambda(R)=R^{3/2+o(1)}$.
  - Forbidden route confirmed: plain Cauchy–Schwarz stops at exponent 1 (cheap deep sinks).

## Second pass (2026-12-08): verdict
Constructor B: Theorem RS′ and Corollary 5.3′ (Λ(R) ≤ 26R^{3/2}(log R)^{1/4}) VERIFIED (hostile B + blind B); A's Lemma 5.1 and Prop 5.2 now blind-checked too. N064 stays PARTIAL (stronger). See AUDIT.md.

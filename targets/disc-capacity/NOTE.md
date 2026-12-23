STATUS (2026-12-07 21:10 UTC): note final for the first pass; the §6 ledger is synced with constructor_A.md v1. Nothing is audited yet.

# N147 / P026-Q2 — Disc version with capacity (Borichev–Nazarov–Sodin)

Author: Curated by Paata Ivanisvili.

## 1. Source
A. Borichev, F. Nazarov, M. Sodin, *Lower bounds for quasianalytic functions, II. The Bernstein quasianalytic functions*,
Math. Scand. 95 (2004), no. 1, 44–58, DOI 10.7146/math.scand.a-14448, arXiv:math/0301217. §6 "Remarks and questions",
6.2 "Potential theory approach", p. 15 of arXiv v2 (TeX `data/src/P026/main.tex`, lines 732–757).

Setting of P026-Q1 (lines 737–745, verbatim):
> Let $u$ be a subharmonic function in the complex plane $\mathbb C$ with compactly supported Riesz measure $\mu$, $\mu(\mathbb C)\le 1$,
> and let $u|_{[0,1]}\le 0$. Let $E\subset[0,1]$ be a subset of positive measure such that $u|_E\le-\delta$.
> **Problem.** *Given $c$, $0<c<1$, estimate from below the length of the set $\{x\in[0,1]:u(x)\le-c\delta\}$.*
> An "ideal" lower bound would be $|E|^c$, which is true in the trivial limiting cases $c=0$ and $c=1$. Probably, our polynomial
> comparison lemma (combined with a suitable atomization of the Riesz measure $\mu$) yields an "asymptotic" lower bound $|E|^{c+\epsilon}$.

P026-Q2 (lines 755–757, verbatim):
> One can also ask a similar question replacing the unit interval by the unit disk. In this case, probably, one should deal with
> capacity instead of linear measure.

## 2. Precise restatement
Notation. $U_\mu(z)=\int\log|z-\zeta|\,d\mu(\zeta)$. $\operatorname{cap}$ = logarithmic capacity (disc of radius $r$: $r$; segment of
length $\ell$: $\ell/4$); for Borel sets, inner capacity (= outer, by capacitability). $\mathbb T=\partial\mathbb D$.
$G(z,w)=\log\bigl|\frac{1-\bar wz}{z-w}\bigr|$ (Green function of $\mathbb D$); for compact $K\subset\mathbb D$,
$V_{\mathbb D}(K)=\inf\{\iint G\,d\lambda\,d\lambda:\lambda\text{ a probability measure on }K\}$ (Green energy), and the
**Green capacity** $\operatorname{cap}_{\mathbb D}(K):=e^{-V_{\mathbb D}(K)}$ (inner for Borel sets). For pseudo-hyperbolic discs
$\operatorname{cap}_{\mathbb D}\{|\varphi_a|\le\rho\}=\rho$, $\varphi_a(z)=\frac{z-a}{1-\bar az}$.

Admissible triples $\mathcal A$: $(u,E,\delta)$ with $u=U_\mu-M$, $\mu\ge0$ compactly supported, $\mu(\mathbb C)\le1$, $M\in\mathbb R$,
$u\le0$ on $\mathbb D$; $\delta>0$; $E\subset\mathbb D$ Borel, $\operatorname{cap}E>0$, $u\le-\delta$ on $E$. Put
$A_t:=\{z\in\mathbb D:u(z)\le-t\}$. Fix $c\in(0,1)$. All constants below are absolute unless their dependence is shown.

* (Q-ideal) $\operatorname{cap}A_{c\delta}\ge(\operatorname{cap}E)^c$ for all of $\mathcal A$.
* (Q-κ) There is $\kappa(c)>0$ with $\operatorname{cap}A_{c\delta}\ge\kappa(c)(\operatorname{cap}E)^c$.
* (Q-unif) For some $\gamma\in[c,1)$ and $\kappa>0$: $\operatorname{cap}A_{c\delta}\ge\kappa(\operatorname{cap}E)^{\gamma}$ for all of $\mathcal A$.
* **(Q-δ₀) main open formulation** (the analogue of the BNS comparison lemma, whose smallness threshold depends on $\delta_0$):
  for all $\varepsilon,\delta_0>0$ there is $\kappa=\kappa(c,\varepsilon,\delta_0)>0$ such that $(u,E,\delta)\in\mathcal A$, $\delta\ge\delta_0$,
  $\operatorname{cap}E\le\kappa$ imply $\operatorname{cap}A_{c\delta}\ge(\operatorname{cap}E)^{c+\varepsilon}$.
* (Q-log) logarithmically corrected conjecture (implies Q-δ₀):
  $\operatorname{cap}A_{c\delta}\ge\kappa(c)\,(\operatorname{cap}E)^c\,\min\{1,\delta/\log(1/\operatorname{cap}E)\}^{1-c}$.

Variants: (V-G) Green capacity $\operatorname{cap}_{\mathbb D}$ in place of $\operatorname{cap}$, with no mass condition (only $u$
subharmonic on $\mathbb D$, $u\le0$); (V-int) $E\subset\overline{D}(0,r)$, $r<1$; (V-atomic) $\mu$ finitely atomic, e.g.
$u=\frac1n\log|P|-M$; (V-untr) untruncated sets $L_t=\{z\in\mathbb C:u\le-t\}$; (V-circle) circle analogue of N146
($u\le0$ on $\mathbb T$, $E\subset\mathbb T$, arc length).

Elementary remarks (proved in constructor_A.md §1): WLOG $E=A_\delta$; $u\le0$ on $\mathbb D$ iff $u\le0$ on $\mathbb T$ iff
$u\le0$ on $\overline{\mathbb D}$; $u\le m\log^+|z|$ on $\mathbb C$ ($m=\mu(\mathbb C)$); the trivial bound
$\operatorname{cap}A_{c\delta}\ge\operatorname{cap}E$ (exponent $1$) always holds. Scaling: $(u,\delta)\mapsto(\lambda u,\lambda\delta)$,
$0<\lambda\le1$, preserves $\mathcal A$, so small $\delta$ is the large-mass regime. Any power bound with exponent $<1$ must therefore
let its constants depend on a lower bound for $\delta$ (see §5).

## 3. Known results
* BNS spreading lemma (§2): $P\in\mathcal P_n$, $\|P\|_{[-1,1]}\le1$, $\delta\ge\delta_0>0$, $0<c_0\le c<1$, $0<\varepsilon<\frac{1-c}{2-c}$,
  $|E|<\kappa(\delta_0,\varepsilon,c_0)$, $\|P\|_E\le e^{-\delta n}$, $E\subset I$ interval, $|I|\le|E|^{\frac1{2-c}+\varepsilon}$ ⟹
  $\|P\|_I\le e^{-c\delta n}$. Comparison lemma (§3): with $\mathcal E_P(\delta)=\{x\in[-1,1]:|P|\le e^{-\delta n}\|P\|\}$,
  $\delta\ge\delta_0$, $0<t_0\le t<1$, $0<\gamma<1-t$, and $|\mathcal E_P(\delta)|$ small depending on $(\delta_0,\gamma,t_0)$:
  $|\mathcal E_P(t\delta)|\ge|\mathcal E_P(\delta)|^{t+\gamma}$. Nothing is stated for the disc.
* Interval version N146 (this project, verified; `targets/mini-observations/AUDIT.md`, O2′): $u_m=m\log|z|+(1-m)\log|z-2|+H(m)-\log2$
  gives $|\{u_m\le-c\delta\}|\le e(2m)^{1-c}|E|^c$ for $\delta>(\log2)/c$, so no $\kappa(c)|E|^c$; the loss is of order
  $(\log(1/|E|))^{-(1-c)}$; the bound $|E|^{c+\varepsilon}$ is open.
* Untruncated atomic case (openness check, re-derived): $\mu$ finitely atomic of mass $m$ ⟹ $\operatorname{cap}L_t=e^{(M-t)/m}$ and
  $\operatorname{cap}L_{c\delta}\ge(\operatorname{cap}L_\delta)^c$. For general $\mu$ only $\operatorname{cap}L_t\le e^{(M-t)/m}$
  (e.g. $\mu$ = arc length on $\mathbb T$: $L_t=\emptyset$ for $t>M$).
* Potential theory used (statements with hypotheses in constructor_A.md §0): Frostman's theorem; Green function $g_K$ of
  $\widehat{\mathbb C}\setminus K$ and $\operatorname{cap}\{g_K\le R\}=e^R\operatorname{cap}K$; Bernstein–Walsh inequality; Poisson–Jensen
  formula; Harnack; balayage onto $\mathbb T$; capacitary potential (réduite) and Green capacity in $\mathbb D$; non-thinness of connected
  sets (Ransford, Thm 3.8.3); pseudo-hyperbolic discs are Euclidean discs.

## 4. Case split
(a) Interior: $E\subset\overline D(0,r)$. (b) Boundary, separated: $E\subset D(a,s)$, $s\le\frac12(1-|a|)$ (the Möbius regime).
(c) Boundary-touching: $E$ has diameter much larger than its distance to $\mathbb T$ (the half-disc regime). Heuristically this regime
contains a circle analogue of the open $|E|^{c+\varepsilon}$ question of N146: near a boundary atom the sublevel sets are half-discs
whose capacity is comparable to their trace on $\mathbb T$, and the constraint $u\le0$ lives on $\mathbb T$.
(d) Small $\delta$ versus $\delta\ge\delta_0$. (e) Atomic versus general $\mu$; the truncated problem is insensitive to this.

## 5. Forbidden / false routes
* Uniform-in-$\delta$ exponents $<1$ are false (Q-unif fails; constructor_A Prop. C). Every proof must use $\delta\ge\delta_0$ and the
  mass bound.
* Constant-factor ideal bound (Q-κ) is false even for fixed $\delta$ (Prop. C: loss $\asymp(\delta/\log(1/\operatorname{cap}E))^{1-c}$).
* The untruncated exact formula cannot be restricted to $\mathbb D$: the part of $L_t$ outside $\mathbb D$ can carry almost all of
  $\operatorname{cap}L_t$ (discretized Möbius example). Atomic approximation of $\mu$ does not preserve sublevel capacities (arc length on
  $\mathbb T$ versus $\frac1n\log|z^n-1|$).
* The two-constants theorem alone (no mass bound) cannot beat the factor $\operatorname{dist}(E,\mathbb T)^{1-c}$ (pure Green potentials
  $-mG(\cdot,a)$ are sharp for it). Bernstein–Walsh with the total mass is weak when most mass is far from $E$ (Möbius: mass on
  $\mathbb T$).

## 6. Claim ledger (constructor A, `constructor_A.md`; all unaudited)
* C0 [proved] (§1) Reductions: WLOG $E=A_\delta$; $u\le0$ on $\mathbb D$ ⟺ on $\mathbb T$ ⟺ on $\overline{\mathbb D}$; $u\le m\log^+|z|$.
* C1 **[proved]** (§2, Thm A) (V-G) holds exactly, with no mass condition: if $u$ is subharmonic on $\mathbb D$, $u\le0$, $u\le-\delta$
  on Borel $E\subset\mathbb D$, then $\operatorname{cap}_{\mathbb D}(A_{c\delta})\ge(\operatorname{cap}_{\mathbb D}E)^c$; equality for
  $u=-mG(\cdot,a)$. So with Green capacity the "ideal" bound is true and sharp.
* C2 **[proved]** (§3, Thm B) (V-int): $\operatorname{cap}A_{c\delta}\ge(1-r^{2c})\,\sigma_E^{-c}\,(\operatorname{cap}E)^c$, where
  $E\subset\overline D(0,r)$ and $\sigma_E=\sup_{z,w\in E}|1-\bar wz|\le1+r^2$. This needs no mass condition. In case (b) it gives
  $\ge\frac c2 3^{-c}\eta^{1-c}(\operatorname{cap}E)^c$, $\eta=1-|a|$; the order $\eta^{1-c}$ is sharp.
* C3 **[proved]** (§4, Prop C, Möbius family $u=m\log|\varphi_a|$, realized with $\mu(\mathbb C)=m\frac{1+|a|}{1-|a|}\le1$):
  (i) Q-unif is false for every $\gamma<1$; (ii) for every fixed $\delta>0$,
  $\operatorname{cap}A_{c\delta}\le(4\delta/\log(1/\operatorname{cap}E))^{1-c}(\operatorname{cap}E)^c/(1-e^{-2c\delta/m})$ along the family,
  so Q-κ (hence Q-ideal) is false. Q-δ₀ and Q-log are untouched.
* C4 [proved] (§5, Lemma S) Background bound at one atom: if $u=m\log|z-a|+U_{\mu'}-M\le0$ on $\mathbb T$, $\mu'\ge0$,
  $\mu'(\mathbb C)\le1$, then $U_{\mu'}(a)-M\le\min\{m\log\frac1{1-|a|^2},\,m\log(e/m)\}$. The effective local scale at an isolated
  atom of mass $m$ is therefore $\ge m/e$.
  (An earlier "Corollary C4′: Q-log for one-atom dips in case (b)" is withdrawn and not claimed. It needs a routine Harnack step
  on the background that is not written; see constructor_A Remark S1.)
* C5 (§6) Untruncated case: [proved] $\operatorname{cap}L_t\le e^{(M-t)/m}$ for every sublevel set $L_t=\{U_\mu-M\le-t\}$
  ($\mu(\mathbb C)=m$). For finitely atomic $\mu$ this holds with equality and gives (V-untr) with exponent $c$. The exact formula
  $m\log\operatorname{cap}L_t=M-t-\int g_{L_t}\,d\mu$ for continuous potentials is only a sketch and is not claimed.
* C6 [numerical] (§7, `code_A/lemma_S_lp.py`, a discretized LP): for every $m\in\{0.2,0.05,0.01\}$, the maximal background in
  Lemma S saturates as $\eta=1-|a|\to0$ at $\approx m\log(1/m)-0.4m$. So the local scale is $\approx1.5m$ and Lemma S is sharp up to
  $O(m)$. This is evidence only.
* Missing lemma ML (constructor_A §8, boundary-touching multi-atom case (c)). There is an absolute $C$ such that the following holds.
  Let $(u,E,\delta)\in\mathcal A$, $z_0\in A_\delta$, $r\in(0,1)$, and $m_r=\mu(D(z_0,r))$. If $m_r\ge Cr$, then
  $\operatorname{cap}\bigl(A_{c\delta}\cap\overline D(z_0,m_r/C)\bigr)\ge C^{-1}m_r^{1-c}\bigl(\operatorname{cap}(A_\delta\cap\overline D(z_0,r))\bigr)^c$.
  ML combined with a stopping-time choice of $(z_0,r)$ would give Q-log, but that step is not written either. Q-δ₀ and Q-log remain
  **open**. Heuristically, (c) is the circle analogue of the open "$c+\varepsilon$" question of N146.

## Fixes after the hostile audit and the blind reconstruction (2026-12-07 14:13 PT)
- Ledger C3(ii) was false as stated (dropped (1 + o(1))). Correct explicit form: cap A_{cδ} ≤ (4δ/log(1/cap E))^{1−c}(1 + (m/δ)log((1+m)²/(4m)))^{1−c}
  (cap E)^c/(1 − e^{−2cδ/m}).
- Prop. C(iii): the loss is ≍_c m^{1−c} for L ≥ 1; it is of order (δ/log(1/cap E))^{1−c} exactly when δ/m ≳ log(1/m) (e.g. δ fixed, m → 0).
- Theorem A: the equality case needs E = A_δ (blind). Theorem B: increasing compacts; Remark B2: scope argument. Other fixes: `audit_hostile.md` §7.
- Literature: Theorem A known in substance (Kołodziej 2005); Theorem B routine; Prop. C and Lemma S new as far as we can tell.

## Added 22 December 2026 (00:21 PT)
Q-δ₀ and Q-log, which are called open above, have been proved: `targets/disc-capacity-2/AUDIT.md`, sheet N147. The paper `paper/disc-capacity` says so since version 1.1.

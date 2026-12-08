STATUS (2026-12-08, first pass): literature verdict STILL OPEN. Constructor A: rigorous partial results (unaudited) and
**strong numerical evidence for a counterexample** near the discs of radius √2 and 2/√3; no rigorous counterexample yet.
The gap is one lemma (A9, L*$_0$): an exponentially small obstruction, which is proved to exist at the linear level and is seen numerically, must be
cancelled by the free $R$-odd modes.

# Target barker-larman-planar — the planar Barker–Larman problem (P137-Q5 / N116)

Status: literature verdict STILL OPEN (`catalog/openness/D_convex.md`, block "P137-Q5", lines 306–331; Step-0 recheck below).
Claim tags: [proved] (pointer to a written proof; "unaudited" until AUDIT.md has a hostile audit and a blind reconstruction, both VALID),
[conditional on X], [numerical] (evidence only), [failed], [to prove].

## 1. Source (verbatim, with locations)
- M. A. Alfonseca, F. Nazarov, D. Ryabogin, V. Yaskin, *Analysis and geometry near the unit ball: proofs, counterexamples, and open
  questions*, in: Harmonic Analysis and Convexity, Adv. Anal. Geom. 9, De Gruyter 2023, pp. 445–468, DOI 10.1515/9783110775389-011.
  Authors' preprint (Mar 2023), §7, p. 22 (local text `data/pdf/P137.txt`, lines 1130–1166):
  > Problem 5. ([BL]). Do there exist two convex bodies $K_1, K_2\subset\mathbb R^2$ containing the disc of radius 1 in their interiors
  > such that for every $e\in S^1$, $\mathrm{length}(K_1\cap(e^\perp+e)) = \mathrm{length}(K_2\cap(e^\perp+e))$ but $K_1\neq K_2$?
  >
  > We do not know the answer to any of these questions even in a small neighborhood of the unit ball.
- [BL] D. Barker, D. G. Larman, *Determination of convex bodies by certain sets of sectional volumes*, Discrete Math. 241 (2001) 79–96,
  Conjecture 2: "Suppose that K1, K2, L ⊂ R^n are convex bodies with L ⊂ int K1 ∩ int K2; further assume that whenever H ⊂ R^n is a
  hyperplane supporting L, the (n-1)-volumes |K1 ∩ H| and |K2 ∩ H| are equal. Then K1 = K2." Problem 5 is the case n = 2, L = B.

## 2. Precise statement, notation, ambiguities fixed
- $B$ = closed unit disc centred at $0$; convex body = compact convex set with non-empty interior; $\mathcal K=\{K: B\subset\operatorname{int}K\}$.
- $u(\theta)=(\cos\theta,\sin\theta)$, $v(\theta)=(\sin\theta,-\cos\theta)$, $L_\theta=\{\langle x,u(\theta)\rangle=1\}=e^\perp+e$ for $e=u(\theta)$;
  $x(\theta,s)=u(\theta)+s\,v(\theta)$ ($s>0$: clockwise side). For $K\in\mathcal K$: $r_K(\theta)=\max\{s\ge0:x(\theta,s)\in K\}$,
  $\tilde r_K(\theta)=\max\{s\ge0:x(\theta,-s)\in K\}$, $\ell_K=r_K+\tilde r_K$ = length$(K\cap L_\theta)$ (1-dim. Lebesgue measure).
- Poncelet map on lines: $\sigma_K(\theta)=\theta+2\arctan\tilde r_K(\theta)$; then $r_K\circ\sigma_K=\tilde r_K$ and $\sigma_K^{-1}=\mathrm{id}-2\arctan r_K$.
  Chord map (BL): $T_\ell(\theta,r)=(\theta+2\arctan(\ell(\theta)-r),\ \ell(\theta)-r)$; it depends only on $\ell$ and leaves every graph $r=r_K$ with $\ell_K=\ell$ invariant.
- Disc of radius $R=\sec\beta$, $\beta\in(0,\pi/2)$: $r\equiv\tan\beta$, $\sigma=$ rotation by $2\beta$, rotation number $\beta/\pi$.
- **(BL)** For $K_1,K_2\in\mathcal K$: $\ell_{K_1}\equiv\ell_{K_2}\Rightarrow K_1=K_2$? (Problem 5 asks for a counterexample; "yes" to (BL) = no counterexample.)
- **(CE$_{p/q}$)** ($q$ even): for every $\varepsilon>0$ there are $K_1\ne K_2$ in $\mathcal K$, $\varepsilon$-close in $C^\infty$ to $\sec(\pi p/q)B$, with $\ell_{K_1}=\ell_{K_2}$.
- **(LU)** local uniqueness: near a disc, in a stated topology/class, $\ell_{K_1}=\ell_{K_2}\Rightarrow K_1=K_2$.
- Fixed: no smoothness/symmetry assumed in (BL); "disc of radius 1" is centred at the origin (translate); interiors are strict (touching is BL Thm 3).

## 3. Known results (exact hypotheses)
- [BL] Thm 1: $K\in\mathcal K$ with $\ell_K$ constant ⟹ $K$ is a disc centred at $0$. (Santaló, *Two characteristic properties of circles
  on a spherical surface* (Spanish), Math. Notae 11 (1951) 73–78, had the spherical analogue; noted in Ryabogin–Yaskin–Zvavitch's survey
  *Harmonic analysis and uniqueness questions in convex geometry*, which also states that the problem is "still unknown, even in dimension 2".)
- [BL] Lemma 1: all polygons inscribed in $K$ with edges supporting $B$ have the same number $N(K)$ of vertices ($N(K)=-1$ if none).
  Lemma 2: $K\ne M$ in $\mathcal K$ with equal chords on all lines supporting $B$ ⟹ $N(K)=N(M)$ is even (proof via area preservation, credited to C. A. Rogers).
- [BL] Thm 2: equality for all lines supporting $(1-\varepsilon')B$, $0\le\varepsilon'\le\varepsilon$ ⟹ $K_1=K_2$. Thm 3: $K_i\supset B$ with
  $\partial K_i\cap B$ single points and equal chords ⟹ $K_1=K_2$. Thms 4–5: higher-dimensional variants (codimension ≥ 2; countably many radii, $d$ odd).
- Polygons/polytopes: Xiong–Ma–Cheung (polygons in $\mathbb R^2$, as cited in the RYZ survey); V. Yaskin (2011), polytopes in $\mathbb R^n$.
- Hedgehog-type inner bodies, polygons: Canad. Math. Bull. (2026), DOI 10.4153/S0008439526102355. Yaskin–Zhang, Israel J. Math. 220 (2017) 763–790.
- Fish–Ryabogin–Sun–Yaskin, arXiv:2610.10229: equality for infinitely many distances $t$ with an accumulation point ⟹ $K_1=K_2$ (all $n\ge2$);
  they state the problem "remains open even in the plane".
- Higher dimensions, constant-section analogue: Haddad–Ryabogin arXiv:2605.00299 ($\mathbb R^4$, bodies of revolution, arithmetic conditions);
  Haddad arXiv:2609.10257 (approximate counterexample in $\mathbb R^4$); S. Chen, *A counterexample to the Barker–Larman problem in dimension
  three* (unrefereed preprint, Nov 2026; text carries the identifier 2611.00442v1): an origin-symmetric non-spherical body of revolution in
  $\mathbb R^3$ with the same tangent-plane section areas as a ball, by bifurcation at a Legendre resonance plus Newton iteration with
  small-divisor estimates. It does not touch the planar problem (in the plane a disc partner is excluded by BL Thm 1).
- Step 0 (2026-12-08): arXiv listing search "Barker Larman" / "chord" + "tangent" + "convex" (newest first), web search: nothing newer
  than the items above on the planar question; the planar problem is still open.

## 4. Case split and tractable sub-questions
(a) **Near discs with $\beta/\pi=p/q$, $q$ odd.** Linearization $u\mapsto u+u(\cdot+2\beta)$ (multiplier $1+e^{2im\beta}$) is invertible, and
any counterexample pair needs $N\ge\pi/(q\eta)$ lenses if $\|r_{K_1}-\tan\beta\|_\infty\le\eta$ (constructor A, Thm C). (LU) holds in every
class with a bounded number of boundary intersections. (LU) in a full $C^k$ neighbourhood is *not* easier than (b): see §5.
(b) **Near discs with $q$ even** (kernel = frequencies $m\equiv q/2 \pmod q$). Ansatz $K_2=gK_1$ with $g$ a rotation such that $\ell_{K_1}$ is
$g$-invariant but $K_1$ is not: $q=4$, $g=R_{\pi/2}$; $q=6$, $g=-\mathrm{id}$ (the catalogue's $K_2=-K_1$ candidate). Exact reduction and
formal solution in constructor A §5–6; numerics §7.
(c) **Bodies $C^k$-close to the unit-radius-free picture** (any $R$): reduces to (a)/(b) and irrational $\beta/\pi$ (small divisors).
(d) **Symmetric bodies**: centrally symmetric pairs have $\pi$-periodic $\ell$; the $q=4$ construction is inside the class of bodies symmetric
in both axes. Finite-dimensional classes (trigonometric-polynomial radial functions, ellipses, polygons) are rigid near $q$-odd discs.

## 5. Forbidden / false routes
- Plain implicit function theorem at a disc: infinite kernel (q even) or small divisors (β/π irrational); at q odd the nonlinear map
  loses derivatives through drift of the rotation number of $\sigma_K$ (rational rotation numbers are not stable).
- "Local uniqueness near q-odd discs in a $C^k$ ball": every such ball contains q-even discs; if (CE$_{p/q}$) holds for all even q
  (numerically supported for q = 4, 6), (LU) fails in every $C^k$ neighbourhood of every disc. Only class-restricted (LU) is possible.
- Using BL Lemma 2 ("N odd ⟹ unique") to get near-disc rigidity: even-N bodies are dense near every disc.
- Treating machine-precision residuals as proof: an obstruction exponentially small in the perturbation size (separatrix splitting
  at the parabolic 4-periodic orbit) is invisible in double precision.
- Fixing the $R$-odd part $w$ and solving for $v$: for fixed $w$ the linearisation has an infinite-dimensional cokernel (A7$'$). The formal
  series in $\delta$ for $w=\delta\sin2\theta$ appears divergent, and numerically the fixed-$w$ problem has a defect of about $3e^{-\pi^2/(4\delta)}$ that does not go away. Summing
  the formal series will not give L*; the freedom in $w$ is needed.
- Pairs of centred ellipses $(E,R_{\pi/2}E)$: $\ell_E=2ab\sqrt{h^2-1}/h^2$, $h^2=a^2\cos^2\theta+b^2\sin^2\theta$, is not $\pi/2$-periodic unless $a=b$ [proved, elementary].

## 6. Claims ledger (constructor A; proofs in `constructor_A.md`)
**Coordinator's verdict (interim, 2026-12-08 13:38 PT; `AUDIT.md`):** VERIFIED (hostile + blind): Theorem A, Proposition 2, Theorem C(b)–(d). Hostile only: Propositions 3–6. Near-counterexamples numerical (confirmed at 40 digits). **N116 PARTIAL (modest).** Lemma L* open (phase 2 running). Tags below are constructor A's.
- A1 [proved, unaudited; §2 Prop 1] Coordinates: $r_K\circ\sigma_K=\tilde r_K$, $\sigma_K$ an orientation-preserving circle homeomorphism; $T_\ell$
  preserves $d\theta\,dr$; $\ell=\tau(\sigma-\mathrm{id})+\tau(\mathrm{id}-\sigma^{-1})$, $\tau(x)=\tan(x/2)$.
- A2 [proved, unaudited; §3 Thm A] First variation $\dot\ell=h+(h\circ\sigma)\sigma'$, $h=\dot r$; kernel $=\{h:\sigma^*(h\,d\theta)=-h\,d\theta\}$; it is $0$ if
  $\rho(\sigma)\notin\mathbb Q$ or $\rho=p/N$ with $N$ odd; for $N$ even it is $\ne0$ iff $\sigma^N=\mathrm{id}$ on an open arc ($\sigma\in C^1$).
- A3 [proved, unaudited; §4 Prop 2] BL Lemma 2 reproved with: $\rho(\sigma_1)=\rho(\sigma_2)=p/N$, $N$ even, $N\ge4$, $\{r_1\ne r_2\}$ has ≥ N components;
  exact cocycle $w\circ\sigma_1=-(1-c\,r_2'(\eta))w$, $w=r_1-r_2$, $c\in(0,2]$.
- A4 [proved, unaudited; §4 Thm C] $\|r_{K_1}-\tan\beta\|_\infty\le\eta$ ⟹ $|\rho(\sigma_1)-\beta/\pi|\le\eta/\pi$; for $\beta/\pi=p/q$, $q$ odd, a counterexample needs
  $N\ge\pi/(q\eta)$; (LU) for degree-$d$ trigonometric radial functions if $\eta<\pi/(2dq)$; globally, $|\partial K_1\cap\partial K_2|$-components $<4$ ⟹ $K_1=K_2$.
- A5 [proved, unaudited; §5 Prop 3] Exact Lagrange series: $\ell=2\rho_0+u+u\circ R+\sum_{n\ge1}\frac1{n!}\partial^n[B_n(u)]\circ R$ ($u=r-\tan\beta$, $R$ = shift by $2\beta$,
  $B_n(w)=\int_0^w(2\arctan(\rho_0+s)-2\beta)^n ds$), convergent for small analytic $u$. There is also an exact non-perturbative flux identity
  $\ell_K=2\rho_0+u+u\circ R+\Phi_K'$, and the exact derivative $P'(u)h=\int_\theta^{\zeta_u(\theta)}h$ with $P(u)=\sum_n\frac1{n!}\partial^{n-1}B_n(u)$. [numerical check: `code_A/check_expansion.py`]
- A6 [proved, unaudited; §5 Prop 4] For $q=4$ and centrally symmetric $K$ with $u=v+w$ ($v$ $R$-even, $w$ $R$-odd): $\ell_K=\ell_{R_{\pi/2}K}$ iff $Q(v,w):=P(v+w)-P(v-w)=0$, and $K\ne R_{\pi/2}K$ iff $w\ne0$.
- A7 [proved, unaudited; §6 Prop 5] **Formal solution to all orders**: $Q(wg,w)=w^2G(g,w)$ term by term, with $G=2\kappa g+N(g,w)$ and $N=O(w)$.
  So for every $R$-odd $w_1$ there is a unique formal $v=\delta w_1\sum_k\delta^{2k+1}g_{2k+1}$, with $v_2=w_1(w_1-3w_1')/6$ at $\beta=\pi/4$. Exact computer algebra confirms this through $\delta^{11}$
  (`code_A/formal_jets.py`). For a solution, $v=0$ at the zeros of $w$, and the four common boundary points of $K$ and $R_{\pi/2}K$ lie on the circle $|x|=\sqrt2$.
- A7$'$ [proved, unaudited; §6 Prop 6] **Fixed-$w$ obstruction**: $\partial_vQ\,h=\int_{\zeta_{v-w}}^{\zeta_{v+w}}h$. This is a cohomological equation $H\circ\psi-H=\tilde f$ for a
  circle diffeomorphism $\psi$ whose fixed points are hyperbolic and are exactly the zeros of $w$. Its range has infinite codimension: orbit sums must
  be constant on each arc. [heuristic] For analytic data these conditions are exponentially small in $\delta$, so they are invisible to all orders.
- A8 [numerical; §7] Reflection-symmetric trigonometric-polynomial bodies $K$ (degree 24–32) near $\sqrt2B$ with
  $\max|\ell_K(\theta)-\ell_K(\theta+\pi/2)|\le2\cdot10^{-13}$ (direct root-finding check) while $\max|\rho_K-\rho_{R_{\pi/2}K}|=0.04$–$0.5$; convex, $\min\rho\ge1.2$.
  Same for $(K,-K)$ near $\frac2{\sqrt3}B$ ($\le4\cdot10^{-14}$ vs $0.04$). Degree-$M$ truncations leave residual $O(\delta^{M+1})$.
  [numerical] The simplest formal family $w=\delta\sin2\theta$ shows Gevrey-type growth: $\sup|v_{2k}|=0.59,0.72,3.7,37,602$.
  [numerical] **Fixed-$w$ plateau** (`code_A/fixed_w_test.py`). With $r_K=1+v+\delta\sin2\theta$, the overdetermined least-squares defect does not decrease with $K$; it is $(2\text{–}3.4)e^{-\pi^2/(4\delta)}$ for
  $\delta\in[0.1,0.3]$, e.g. $5.8\cdot10^{-11}$ at $\delta=0.1$ and $1.2\cdot10^{-5}$ at $0.2$. The exponent is the one A7$'$ predicts, since $\psi$ is close to the time-one map of $2\delta\sin2\theta\,\partial_\theta$. With the $R$-odd modes free,
  the defect is $10^{2.5}$–$10^{9}$ times smaller (the free runs are truncation-limited), e.g. $6.7\cdot10^{-15}$ at $\delta=0.2$ with degree 32. So the free modes cancel a real, nonzero obstruction.
  [failed/inconclusive] Two 40–50-digit Newton sweeps on the underdetermined system (`code_A/hp_sweep*.log`).
- A9 [to prove] **Missing lemma L***: for small $\delta$ there is an exact analytic solution $(v,w)$ of $Q=0$ with $w=\delta\sin2\theta+o(\delta)$. Dynamically, one
  heteroclinic connection of $T_\ell^4$ between consecutive parabolic (monkey-saddle) points does not split. L* ⟹ (CE$_{1/4}$) ⟹ answer to Problem 5 is YES.
  Smallest form, **L*$_0$**: the variations $k$ of the $R$-odd part, through $\partial_wQ\,k$, fill the cokernel of A7$'$, with tame estimates, so a Newton scheme converges.

# Target energy-chain — uniform L^∞ bound for Nazarov's forced energy-preserving chain (W001-Q7)

Status: literature verdict STILL OPEN (catalog/openness/W001_unsolved_page.md). Attack launched 2026-12-05 23:45 PT.
Claim tags: [proved], [conditional on X], [numerical], [failed].

## 1. Source (verbatim)
F. Nazarov, *Unsolved problems* (web page, University of Wisconsin, archived 2006–2010:
https://web.archive.org/web/20080828193020/http://www.math.wisc.edu/%7Enazarov/unsolvedbody.html), problem 7:

> 7) L^{∞}-bound for an energy-preserving chain
> Consider the infinite chain of differential equations du_{0}/dt=f(t)-u_{0}u_{1}, du_{j}/dt=u_{j-1}^{2}-u_{j}u_{j+1} (j≥1). Suppose that at
> the initial moment 0≤u_{j}≤1 for all j and 0≤f(t)≤1 for all t. Can one conclude that u_{j}(t)≤100, say, for all j and for all t.

## 2. Precise question
$f:[0,\infty)\to[0,1]$ measurable; $(u_j)_{j\ge0}$ solves $u_0'=f-u_0u_1$, $u_j'=u_{j-1}^2-u_ju_{j+1}$ ($j\ge1$), $0\le u_j(0)\le1$.
Is $\sup_{j,t}u_j(t)\le C$ for an absolute $C$ (e.g. $100$)? (Global existence in $\ell^\infty$ is part of the question: a uniform bound gives it.)

## 3. Known / observed
- Positivity: $u_j\ge0$ is preserved (if $u_j=0$ then $u_j'=u_{j-1}^2\ge0$; $u_0'=f\ge0$ at $u_0=0$).
- Energy: formally $\frac{d}{dt}\sum_j u_j^2=2fu_0$ (conserved for $f=0$); but the data may have infinite energy.
- Equilibrium $u\equiv\sqrt c$ for $f\equiv c$.
- Context: the case $A=1,\delta=0$ of the dyadic model $u_j'=A^ju_{j-1}^2-A^{j+1}u_ju_{j+1}-\delta a^ju_j$ (Katz–Pavlović / Obukhov-type
  models); Nazarov's note to N. Katz remarks a "Gibbs effect" for $A$ near 1.
- [numerical, checker] simulations peak around 1.40 (a speed-2 front with overshoot ≈ 1.33).

## 4. Claims ledger
- E1 [to prove or refute] uniform bound $\sup u_j(t)\le C$ (find an invariant region; or construct adversarial $f$ / data with unbounded growth).
- E2 [numerical] the true supremum and the worst-case scenarios.

## 5. Forbidden / false routes
- A simple coordinate-wise maximum principle ($u_j\le M$ invariant for some $M$) fails because of front overshoot (numerics > 1.33 with data
  ≤ 1, f ≤ 1); invariant regions must couple neighbouring coordinates.

## 6. Ledger updates
- 2026-12-06 01:05 PT — Killer (`killer.md`) [numerical]: no counterexample; largest sup u = 1.4461429 (site j=10, t=5.118, f ≡ 1, data
  starting 1,0,1, zeros on sites 3–11, alternating block on 12–21; two integrators agree to 1e-8; both truncation closures). Mechanism:
  boundary source u_{−1} = √f ≡ 1 does not drain when u_0 overshoots; the launched front peaks ≈ 0.036 above the steady-front value
  1.4007, +0.009 from an alternating block ahead; happens once, near the boundary. Exhaustive 2^20 binary patterns (best 1.44476),
  CMA-ES, periodic/closed-loop forcing (never beats f ≡ 1), front collisions (≤ 1.4012), random data (≤ 1.4023, decays; pulses decay like
  t^{−1/3}). WARNING: truncation with u_{N+1} = 0 fakes growth. Elementary facts (unaudited): a monotone Σu_j identity; bounded steady
  states are constants; bound 1/(1−t) for t < 1; heuristic: two-site invariant regions fail.
- 2026-12-06 01:35 PT — constructor A (`constructor_A.md`) [claimed, unaudited]: global well-posedness in ℓ^∞ and positivity with
  sup_j u_j(t) ≤ 6.62(1+t) (≈ 6.13t for large t) and ≤ 1/(1−t) for t < 1 (backward-weighted energies + Riccati comparison). [failed]:
  triple-window invariant regions (a plateau-at-1.8 configuration escapes; upwind computation of the smallest region diverges); box sets
  and excess sublevel sets provably not invariant. Missing lemma ML1: sup_{t, i≤j} Σ_{k=i}^{j}(u_k² − 1) ≤ K (⇒ C = √(1+K); numerics
  K ≈ 1.4823, C ≈ 1.58; observed max u ≈ 1.445). Round-2 constructor B launched on ML1 (windowed energy flux identity
  dE_{i,j}/dt = 2u_{i−1}²u_i − 2u_j²u_{j+1}).
- 2026-12-06 03:08 PT — constructor B (round 2) [claimed, audit pending]: B1 √(1+𝒮(t)) ≤ √(1+𝒮(0)) + t ⇒ sup u ≤ 1+t; B2 Ψ = sup_{i≤j}[Σu_k(u_k−1) − ½u_{j+1}]
  has growth rate ≤ c* = 1.1219 ⇒ sup u(t) ≤ 3/4 + √(9/16 + 1.122t) (√t growth). [conditional on exact periodic front] pointwise arguments
  cannot beat √t (excess oscillates along the level-1 front with zero drift). Missing lemma ML-Ψ (time-averaged sup_t Ψ ≤ K_Ψ ⇒ C ≈ 1.84).
  Hostile audit + blind reconstruction of A0, B1, B2 launched; round-3 constructor C on ML-Ψ launched.
- 2026-12-06 04:42 PT — constructor C (round 3) [claimed, audit pending]: C1 exact weighted identity (Σθ^k(u_k−c)², three dissipation
  terms); C2 site-wise all-time bound u_k(t) ≤ 1 + 1.2√(k+5) (any forcing; bound 100 at all sites k ≤ 6800 forever); C3 constant forcing
  f ≡ c²: exponential decay of Σ2^{−k}(u_k−c)², convergence at sites j < ct/ln 2, data in c+ℓ² bounded; C4 weighted ℓ² contraction for
  constant forcing; "dam-regress" lemma; no coordinatewise comparison principle. Boundary-anchored functionals cannot beat √k at site k;
  a uniform bound needs a translation-invariant time-averaged statement (ML-Ψ). Hostile audit + blind reconstruction of C1–C4 launched.
- 2026-12-06 04:01 PT — C1–C4 audits: hostile (`audit_hostile_C.md`) C1 VALID, C2 VALID, C3 VALID WITH FIXES (F1 wording: exponential
  convergence only on cones j ≤ vt, v < c/ln 2; |u_j − c| ≤ √2 m up to j ≤ ct/ln 2 — applied), C4 VALID, C5 VALID, C6 VALID, ML-T VALID,
  C7 retagged [heuristic]. Blind (`blind_reconstruction_C.md`) C2, C3, C4 VALID, sharper u_k ≤ 2^{−1/2} + √((e/2)(k+5/3)).
  ⇒ C1, C2, C3, C4(a)(b) **verified (passed hostile audit and blind reconstruction)**. C5, C6, C2′, C4(c)(d), ML-T: hostile only;
  blind reconstruction launched. Paper `paper/energy-chain/` launched (partial results; the uniform bound remains open).
- 2026-12-06 04:26 PT — blind reconstruction of C2′, C4(c)(d), C5, C6, ML-T (`blind_reconstruction_C2.md`): all VALID (small missing steps
  listed in AUDIT.md). ⇒ all round-3 items **verified (passed hostile audit and blind reconstruction)**; the paper's 'Further structural
  facts' section no longer needs to be separable.

- 2026-12-06 05:41 PT — constructor D (round 4, `constructor_D.md`, `code_D/`): D1 (f ≡ c², zero data) NOT closed. [proved] D1 is a
  single trajectory by scaling; u_j(t)² ≤ 9/2 + defect accumulated along a characteristic (defect = comparison with the copy shifted by one
  site and half a unit of time); exact chain and weighted energy identity for the integrated differences Z; tail, leading-edge,
  localization and bulk lemmas showing ML-W ⇒ ML-Z. [conditional on ML-Z] sup u ≤ κc (κ ≈ 5·10², T₀ = 40). Smallest missing lemma ML-W:
  persistence for all t ≥ T₀ of a 27-site block spectral bound behind the front (top eigenvalue + localization error ≤ −γ), closeness to 1
  for x ≤ −15, and growth rate ≥ λ_* with u ≤ δ on the leading strip. [numerical] ML-Z holds at every snapshot in [10,40] (margin 0.1016);
  reduced bound −0.0948 on [12,39.5]; five other data sets for t ≥ 20. Unaudited; not used in the paper.

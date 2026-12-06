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

Curated by Paata Ivanisvili

# SKETCH (N082, second folder): can h in F = phi (U o h) be bi-Lipschitz?

Started 06:40 PT, Tuesday 22 December 2026 (constructor A).

## Known before
* The map of Nazarov-Polterovich-Sodin is not uniformly bi-Lipschitz (`../bilipschitz-factorization`). All admissible maps have
  mu = kappa conj(u_z)/u_z with a free amplitude.
* Linear problem (LIN) and its dual form (1): `../nodal-bilipschitz/NOTE.md`.

## Plan
1. Decide (1) for many poles (30-40 minutes).
2. Nonlinear step.
3. If one of them fails: the largest class of F for which (Q2-Lip) or (Q2-int) can be proved; or a counterexample to all admissible maps.

## Ideas (first look)
* I1. V = X / f with X real, -Lap X = rho, |grad X| <= C|f|, |X| <= C l |f|, l = regularity scale of f. Works in D if f is zero-free with
  |f'/f| <= C/dist: V = G(.,w)/f (Green function). Fails at reentrant corners of walls of zeros: there the wall has to be moved.
* I2. For the original problem rho = grad(eta).grad(u), eta = log(phi^2) smooth; only this rho is needed, not every |rho| <= |f|.
* I3. Counterexample: walls of zeros with roughness 1/sqrt(n) on n scales (martingale of pole masses). To be tested against I1.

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

## Notes 1 (09:05 PT) -- plan of a proof of (1) = (LIN) for all f. NOT CHECKED YET.
* The hint C (Jensen with p < 1 + Kolmogorov) is not enough as it stands: if m is one-dimensional and rough, all scales of the level sets
  sit near supp m, and int |Theta_zz| over the layers is really log-divergent. One needs the cancellation (square functions).
* Key remark. If |f| ~ 1 on a chord-arc (sawtooth) domain S and Theta is harmonic there, then f psi_z = Theta_zz gives
  ||area function of psi|| ~ ||area function of Theta_z||. So for a bounded density kappa on the boundary (kappa in BMO)
  | int psi (kappa - 1) d omega | <= C ||Theta_z - c||_{L^1(boundary)}   (H^1 - BMO duality).
  So mass can be moved from w not only to harmonic measure but to ANY bounded density with respect to it, in particular only to the part I
  of the boundary where |f| >= A |f(w)|. This gives the gain that harmonic measure does not give.
* Rough domains: Omega_1 = component of {|f| < A|f(w)|}, simply connected, phi: D -> Omega_1. Work with F = (f o phi) phi' in the disc; stop
  at log|F| = -C_1 (loss), log|F| = log A_1 (gain) and at log|phi'| = C_2. Subharmonicity of log|F| gives omega(I) >= C_1/(2(C_1+log A_1)).
* Iteration (contraction): with delta(w) = dist(w, {|f| >= A|f(w)|}) and the kernel k(r) = min(1, r^{-a}), 1 < a <= 2, one wants
  (*) int sigma_w(dw_1) |f(w_1)|^{-1} delta(w_1)^{-1} k(|w_1-z|/delta(w_1)) <= (1/2) |f(w)|^{-1} delta(w)^{-1} k(|w-z|/delta(w)).
  The log-divergence for rough next scales delta(w_1) is removed by throwing away a part of I (Carleson measure selection).
  Then the sum over all generations is <= 2 int dA(w)/|w-z| <= C, which is (1).
* To do: one-step lemma in detail (zeros of f inside the sawtooth, smooth densities), then the nonlinear step.

## Outcome (22 December 2026, about 11:45 PT)
* (1) and (LIN) are FALSE with a uniform constant (Theorem 1). The plan of a positive proof in Notes 1 is therefore dead: the gain by a
  one-step lemma cannot be uniform for rough next scales.
* Nonlinear: for every phi given before F (in particular phi of Lemma 3.3 of the source) and every L there is F without any L-bi-Lipschitz h
  (Theorem 2). Finitely many F exclude every phi (Corollary 2).
* phi chosen after F: tried to deduce it from Theorem 2 (one structure for all phi with the right sign of the flux). FAILS: an error in
  grad log phi enters the data as tau e^b, |tau| ~ r |error|, the mismatch to be excluded is also ~ r, and |e^b| reaches exp(C/r).
  Details: constructor_A.md, end of Section 10. Only L <= 1 + M|lambda| is excluded (Theorem 4).

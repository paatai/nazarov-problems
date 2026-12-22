Curated by Paata Ivanisvili

# Sketch — N134, fifth pass (semi-one-sided-5)

Started Tuesday 22 December 2026, 06:40 PT. **Main problem: N134** (remove the logarithm in Nazarov's Theorem 2.4). No second problem.
Rules: /tmp/coord/WAVE2.md. Earlier passes: `targets/semi-one-sided/`, `-2/`, `-4/` and the paper (version 4).

## 0. Reformulation used throughout (07:00 PT)

For a positive measure mu on the circle of mass M let delta_mu = exp(M - H[mu]) = exp(-2 sum_{q>=1} mu^(q) z^q), where H is the Herglotz
transform. For a finite set K of positive integers let

    cost_mu(K) = min{ ||v||_2 : v in H^2, v(0) = 1, (delta_mu v)^(k) = 0 for k in K }.

The missing lemma (L*) of the paper, for |F| = nu, is |h^(N)| <= sqrt2 rho^nu cost_mu(K) with mu = l chi_E dm, E = T \ F, l = log 1/rho,
M = l(1-nu) (constructor_A.md of semi-one-sided-4, Lemma 2.3). The class {delta_mu : mass M} is exactly
{delta_e o omega : omega Schur, omega(0) = 0}, delta_e = exp(-2Mz/(1-z)) (one atom of mass M at 1): write H[mu] = M(1+omega)/(1-omega).

## 1. The decision (07:40 PT): the proof side is right, and there is a sharp extremal principle

Numerics (`code_A/random_test.py`, `hill.py`; 320 000 random examples and 910 hill climbs, n <= 8, heads up to 120, masses up to 15):

    cost_mu(K) <= D(M, |K|),   D(M, n) = || (exp(2Mz/(1-z)))_{<= n} ||_2  = cost of the dense head {1..n} for one atom.

No violation; equality only for one atom and K = {1,...,n}. Lacunary blocks are far below the bound (`adversary.py`).

**Consequence (if true):** D(M,n) <= r^{-n} exp(2Mr/(1-r)) for every r in (0,1) (Parseval on |z| = r). With M = l(1-nu):
|h^(N)| <= sqrt2 r^{-n} rho^{nu - 2(1-nu) r/(1-r)}. For nu = 1/2, r = 1/4: |h^(N)| <= sqrt2 4^n rho^{1/6}. That is (L*) as stated in the
paper (|F| >= 1/2, every head), hence an affirmative answer to Problem Q with an absolute constant (paper, Proposition 8.1(c)).

**Proved so far:** the dense head K = {1,...,n}: cost = ||(1/delta)_{<=n}|| and 1/delta = E o omega, E = exp(2Mz/(1-z)); Rogosinski's
theorem on subordinate functions (or the majorant principle for exp) gives <= D(M,n).

**Not yet proved:** general K. The certificate supported on {0} u K is useless (`tri_test.py`: it exceeds D by e^55 where the true cost
is e^-14 below D). So a proof must use certificates with frequencies outside K.

## 2. Ideas in progress
- (A) For fixed K, is one atom the worst measure? (test numerically; would reduce to delta_e)
- (B) For delta_e, does moving a head position down into a gap increase the cost? (would give the dense head as the worst)
- Intertwining: T_delta C_omega = C_omega T_{delta_e}, C_omega^* e_0 = e_0, so cost_{delta_e o omega}(K) <= 1/dist(e_0, C_omega^* X_K(delta)).
  True but circular so far.

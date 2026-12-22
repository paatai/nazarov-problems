Curated by Paata Ivanisvili

# N183, second attempt: shock profiles for the Boltzmann equation itself (hard spheres). SKETCH

Started 04:34 PT, first version written in the first hour, Tuesday 22 December 2026. This file is the plan; the proof is in `constructor_A.md`. All kill tests K1-K4 were passed; (M0)-(M4) are Propositions 5.3-5.5 there.

Notation: v = (xi, v') in R x R^2, f >= 0 solves xi d_x f = Q(f,f), Q = hard spheres, kernel |v-v_*| d sigma/(4 pi).
Fluxes: j = int xi f, P = int xi^2 f, E = int xi |v|^2 f, constant in x. c_0 := E - P^2/j > 0 for a shock.
rho = int f, u = j/rho, m_s = int |v|^s f.

## Path chosen: moment estimates that use the special structure of 3-d hard spheres (no entropy, no smallness)

(M0) rho >= j^2/P.
(M1) Test function |xi|. Its flux int xi|xi| f lies in [-P,P] for EVERY f. In a collision xi' is uniformly distributed on [m-r, m+r],
     m = (xi+xi_*)/2, r = |v-v_*|/2 (Archimedes), so the mean of |xi'|+|xi'_*| is >= |v-v_*|/2. Hence for every interval I
     int_I int int f f_* |v-v_*|^2 <= C P (1 + int_I rho dx).
     In the optical variable dy = rho dx: int_Y m_2 dy <= C P (1+|Y|).
(M2) Pointwise bound of the energy density: the kernel |v-v_*| cancels the density 1/(2r) of xi', so for every value of xi
     int |v|^2 Q^+(f,f) dv' <= 2 rho m_2. Duhamel along free flights + damping nu >= rho|v'| gives m_2(y) <= 2P + C int K(y-y') m_2(y') dy',
     K(t) = (1+log_+ 1/|t|) e^{-c|t|}. With (M1) this gives  sup_x int |v|^2 f dv <= C P.  (C universal)
(M3) Povzner inequality for |v|^s, s > 2, in the variable y: d/dy int xi|v|^s f <= -c m_{s+1} + C. For hard spheres the flux is bounded by the
     dissipated moment. So sup_x |int xi|v|^s f| <= C_s and int_Y m_{s+1} dy <= C_s(1+|Y|).
(M4) Local bound of the mass: int xi_+ |v-u|^2 f >= c_0 at every x, so m_{s+1} >= c > 0 at every x; where rho is large the source in (M3) is
     small (cold gas). Hence int_I rho dx <= C(1+|I|).
These are the estimates that were listed as missing for hard spheres in Section 10 of the BGK report.

## Approximation

In the variables z = (xi, |v|^2) of axially symmetric f the three conservation laws are linear: z_1+z_2 = z_1'+z_2'. So on a lattice in the
z-plane collisions conserve all invariants exactly, and the finite-system theorem (Theorem 2 of the BGK report) applies to a true
discretization of the Boltzmann collision operator, without number theory.
Then: lattice -> truncated kernel -> hard spheres, with (M0)-(M4) uniform in the truncation.

## Other ideas (kept as reserve)

1. Discrete velocities on Z^3 + convergence of discrete velocity schemes (Mischler 1997). Drawback: consistency only on average (numbers of
   lattice points on spheres), and the estimates (M1)-(M4) are not available on the lattice.
2. Cut-off Maxwell molecules: exact moment identity
   d/dx int xi^2|v|^2 f = 4u d/dx int xi^3 f - (2/3) lambda E (rho-rho_-)(rho-rho_+)/rho.
   Beautiful, but the flux of the energy tail is not controlled by the dissipation (free path grows with |v|).
3. Slab [-L,L] with data M_-, M_+ (Arkeryd-Nouri) and L -> infinity. Drawback: fluxes are not prescribed, the shock can leave.
4. Opposite direction: could a profile fail to exist at large Mach number (chain through a third state)? The only solutions with constant entropy
   flux are Maxwellians with the given fluxes and cold beams f = rho delta(v-ue_1); c_0 > 0 excludes the beams. So a chain is impossible if the
   limits are compact.

## Kill tests

* K1: (M1) and (M2) for the exact equation, by hand and numerically for random f.
* K2: do (M1)-(M4) survive the truncation of the kernel (bounded velocities, |xi| >= eta)? Hot gas near the boundary of the velocity domain,
  cold gas at the scale eta.
* K3: equi-integrability of f in (x,v): cold dense layers; velocities near xi = 0.
* K4: strong compactness, so that the signed entropy flux int xi f log f passes to the limit; limits at +-infinity.

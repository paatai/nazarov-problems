Curated by Paata Ivanisvili

# N183: shock profiles for the Boltzmann equation at every Mach number. SKETCH

Started 02:44 PT, file created 03:25 PT, last change 05:10 PT, December 22, 2026. Main problem of this folder: N183 only.

## 0. What was known

* Boltzmann equation, hard spheres or hard cut-off potentials: only weak shocks (Caflisch-Nicolaenko 1982, Liu-Yu 2004,
  Metivier-Zumbrun 2009, Pogan-Zumbrun 2018, ...). Every amplitude: only the Broadwell model (Caflisch 1979) and kinetic
  models of scalar conservation laws (Golse, Cuesta-Schmeiser).
* General discrete velocity models: weak shocks (Bose-Illner-Ukai 1998; Bernhoff-Bobylev 2007). No theorem at every amplitude found.
* BGK shock: only approximate, decoupled equations (Khachatryan-Khachatryan 2016). Slab with large data: Ukai 1992 (BGK),
  Arkeryd-Nouri 2000 (Boltzmann).

## 1. Critical check of the proposed plan

* "Global nonnegative nontrivial solutions are strictly positive": FALSE in general for the discrete Boltzmann equation
  (proper closed sets of velocities, boundary equilibria). True for the BGK term, and true for hard spheres in R^3 (A2, Lemma 6.6).
* "Index by continuation to the weak-shock limit": not needed. The exit set of the flux polytope is what one sees from a point
  of the flux leaf, so the index is trivial for every J.

## 2. Ideas and their fate

1. Index without continuation: SURVIVED. `constructor_A.md`, Section 3 (Theorem 2).
2. Discrete Boltzmann equation by a small BGK term: SURVIVED with the exact condition (E) on boundary equilibria (Theorem 4).
3. BGK equation with continuous velocities at every Mach number: SURVIVED (Theorem 1). Maximum principle for the transverse
   temperature, pressure bound from the energy flux, density bound from the entropy production.
4. Hard spheres: first believed out of reach (table in `constructor_A.md`, Section 10). The missing estimate was found:
   particles with |v_1| < r|v| are created close to their position, and a hard-sphere collision spreads v_1 uniformly
   (Archimedes), so int |v|^2 f <= C int v_1^2 f. With it: Theorem 5 in `constructor_A2.md`.
   Failed attempts on the way: pointwise bounds by comparison of hot and cold spots within one mean free path (cold spots cannot be
   excluded that way); lattice approximations of the collision operator (number theory of points on spheres is needed; replaced by
   step functions in v with a correction of the fluxes in a small Maxwellian term); a uniform bound for the density (not needed:
   dense cold spots cost infinite entropy, because fast particles cross them).
5. Opposite direction (non-existence): a chain M_- -> E -> M_+ through a boundary equilibrium E is conceivable for the discrete
   Boltzmann equation for exceptional fluxes J; no example was worked out. For BGK and for hard spheres it is excluded.

## 3. Kill tests

* K1 literature: no earlier theorem found for BGK, for discrete models at every amplitude, or for hard spheres.
* K2 index argument on a one-dimensional polytope: consistent (source and sink between entrance and exit point).
* K3-K5 (BGK): finiteness of sup T, tail of the energy flux without a density bound, density on small scales, spurious
  Maxwellians: all settled in `constructor_A.md`, Sections 5-7. Numerical sanity check at Mach 3 and 8 in `code_A/`.
* K6 (hard spheres) "frozen" states of the truncated equation, all speeds near the cut-off n: excluded by the energy flux (A2, Lemma 4.1).
* K7 (hard spheres) loss of energy flux or concentration at v_1 = 0 in the limit: excluded (A2, Lemmas 5.1, 6.1, 6.2, Prop. 6.3).
* K8 (hard spheres) the limit could be constant or homoclinic: excluded by counting pieces (A2, 8.2-8.3).

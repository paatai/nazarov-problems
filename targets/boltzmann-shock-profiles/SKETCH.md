Curated by Paata Ivanisvili

# N183: shock profiles for the Boltzmann equation at every Mach number. SKETCH

Started 02:44 PT, file created 03:25 PT, December 22, 2026. Main problem of this folder: N183 only.

## 0. What is known (first searches; to be completed)

* Boltzmann equation, hard spheres or hard cut-off potentials: only weak shocks (Caflisch-Nicolaenko 1982, Liu-Yu 2004,
  Metivier-Zumbrun 2009, Pogan-Zumbrun 2018, ...). Every amplitude: only the Broadwell model (Caflisch 1979) and kinetic
  models of scalar conservation laws (Golse, Cuesta-Schmeiser).
* General discrete velocity models: weak shocks (Bose-Illner-Ukai 1998; Bernhoff-Bobylev 2007, with the count of the
  dimensions of stable and unstable manifolds at a Maxwellian). No theorem at every amplitude found so far.
* Conley index for a four-velocity model of a van der Waals gas (Kazmierczak-Piechor 2000, 2002): phase boundaries, not
  the general model. To be credited for the use of the index.

## 1. Critical check of the proposed plan

* "Global nonnegative nontrivial solutions are strictly positive (irreducibility)": FALSE in general for the Boltzmann
  collision term. Proper sets A of velocities that are closed under collisions always exist (one velocity, a pair that has no
  collision partner), so boundary equilibria exist for some fluxes J, and a path in J may hit them. True for the BGK term.
* "Index by continuation to the weak-shock limit": not needed. The index can be computed directly (idea 1).

## 2. Ideas

1. INDEX WITHOUT CONTINUATION (discrete velocities, BGK collision term). Flux polytope P_J = {f >= 0, sum xi_i f_i phi_i = J}
   is compact. On the facet f_i = 0 the flow enters if xi_i > 0 and leaves if xi_i < 0. If J lies in the open moment cone
   (J = sum g_i phi_i, all g_i > 0; for a gas u^2 > T/d, always true for a shock) then y_i = g_i/xi_i lies in the flux leaf and
   sees exactly the exit facets. So the exit set is a deformation retract of P_J and the index is trivial. Hence every
   nondegenerate Maxwellian is joined to another one. Two Maxwellians: a shock profile of any amplitude.
2. Boltzmann collision term with discrete velocities: add eps*(M[f]-f), use 1, let eps -> 0. Works if no boundary equilibrium
   has an entropy flux between the two Maxwellians.
3. CONTINUOUS VELOCITIES, genuine BGK equation on R^d at every Mach number: pass to the limit from discrete xi. A priori bounds
   needed for (rho,u,T). Candidates found: (a) maximum principle for the transverse temperature: T <= P^2/(4 j^2);
   (b) int xi |v-u|^2 f >= q - P^2/j > 0 at every x gives rho T >= p_min; (c) rho <= R_max from the entropy production and a
   blow-up at the maximum of rho. If (a)-(c) survive a hostile reading this is the main theorem.
4. Opposite direction: a discrete model where the two Maxwellians satisfy all jump and entropy conditions but the profile breaks
   into a chain through a boundary equilibrium.
5. Boltzmann equation for hard spheres: list exactly which of (a)-(c) fails.

## 3. Kill tests

* K1: literature: is there already a theorem for BGK or for discrete models at every amplitude?
* K2: idea 1 on the smallest model by hand (one-dimensional polytope).
* K3: (a): is sup T finite for the approximations? (b): uniform smallness of the tail of the energy flux without using rho <= C.
* K4: (c): can the density blow up on a scale smaller than the entropy production sees?
* K5: spurious Maxwellians of the truncated velocity sets.

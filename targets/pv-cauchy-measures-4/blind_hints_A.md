Curated by Paata Ivanisvili

# Hints for a reader who is stuck (main idea and order of the lemmas, no proofs). N054, target pv-cauchy-measures-4

Work with A_nu(x) = x C(nu)(x) = p.v. int x/(x-y) dnu(y). For |x|=|y| the real part of x/(x-y) is 1/2; in general it is 1/2 plus half of a Poisson kernel (with a sign).

1. *Rigidity.* If a circle |z|=r is charged by a positive solution and no charge outside this circle accumulates at it, then Re A_nu is real-analytic on the whole circle and vanishes; compute its mean. So every charged circle needs other charges that accumulate at it.
2. *Tangential problem.* On a finite union K of disjoint c-arcs there is, for given masses of the arcs, exactly one density g (with inverse square root singularities at the end points) with Im A_g=0 on K. One arc: finite Hilbert transform after t=tan(theta/2). Several arcs: Fredholm, uniqueness by the energy.
3. *One step.* Let g>0 be such a density and n=Re A_g the remaining normal component, |n|<=(pi/2)g. Put a layer of density n^+/pi on the circle of radius (1+delta)r and a layer of density n^-/pi on the circle of radius (1-delta)r, take the same mass away from g, let delta->0; the normal component is cancelled. Replace the layers by point masses and the point masses by very short arcs, and solve the tangential problem again. The new normal component is small in L^1. Order of the choices: delta, then the points, then the length of the arcs.
4. *Iteration.* Repeat. The total loss of density on a fixed arc is controlled by a telescoping sum. The measures converge in norm; the weak type inequality on each fixed arc gives the equation in the limit.
5. *Trees.* Make the choices of step 3 depend on a node of the tree of finite sequences, with new radii that stay away from the radii of all earlier nodes that are not predecessors. Infinite branch: step 4. No infinite branch: take a charged node without charged successors and use 1.
6. The set of ill-founded trees is complete analytic.

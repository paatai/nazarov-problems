Curated by Paata Ivanisvili

# Hints (level 2) for the hard-sphere theorem (`blind_statements_A2.md`)

To be opened only after an attempt at level 1 (record the level in the report). Statements of the key steps, without proofs.

**H1.** Work with ds = rho dx: xi d_s f = g - alpha f, alpha(v) = int |v-v_*| f_*/rho dv_* >= |v_perp| (Jensen, axial symmetry). In a collision the new xi is uniform on an interval of length |v-v_*|, so the emission into {|xi| < r|v|}, weighted with |v|^2 and integrated along the free flight, is O(r) times the total energy. Hence sup_s int |v|^2 f <= P/r^2 + C r sup_s int |v|^2 f.

**H2.** Truncation: velocities |v| <= n, |xi| >= 1/n, sharp cut-offs, plus n^{-10}(Maxwellian - f). The energy bound survives, uniformly in n; states in which almost all particles have |v| close to n are excluded for longer than C/n^2 by the flux relation n^2 j - E = int xi (n^2-|v|^2) f.

**H3.** Moments: test with (|v|^2 - B^2)_+^{5/4}. The absorption controls the flux of this moment. So the integral of |v|^{7/2} f over unit intervals in s is bounded, and no energy flux is lost.

**H4.** Compactness: away from xi = 0 the functions s -> int xi psi f dv have bounded variation. S2 excludes concentration on {xi = 0}. If the density tends to infinity at a point s, the gas there is cold (Dirac mass at 0), but fast particles carry the energy flux through it, and then D(f(s)) tends to infinity.

**H5.** S2: relative entropy is lower semicontinuous, so mu x mu x d sigma and its image under the collision map have the same null sets; hence mu has the same null sets as Q^+(mu,mu) and as Q^+(Q^+(mu,mu), Q^+(mu,mu)).

**H6.** Existence for fixed n: finite-dimensional systems (step functions in v; correct the three fluxes in the small Maxwellian term), the retraction argument of the first report (no Lyapunov function is needed), uniqueness of small orbits near an equilibrium by d/ds int xi q^2/M <= -c |q|^2.

**H7.** A limit of profiles may be a constant or may go from M_- to M_-. Every position where int_s^{s+1} j/rho is far from u_- and u_+ costs a fixed amount of entropy. So the line splits into boundedly many pieces, and between two consecutive long pieces, the first near M_- and the second near M_+, one finds the profile.

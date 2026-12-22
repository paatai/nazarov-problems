Curated by Paata Ivanisvili

# Hints (level 2) for Theorems 6 and 7 and Proposition A. No proofs.

1. In a hard sphere collision xi' is uniformly distributed on an interval of length |v-v_*|. So int |v|^s Q^+(f,f) dv_perp <= C int f int |v|^s f for every value of xi.
2. Test function |xi|: its flux int xi|xi| f lies in [-P,P]; its production is >= (1/4) rho int |v|^2 f - (9/4) rho P.
3. Variable y with dy = rho dx. Duhamel along free flights, damping at least rho |v_perp|, and Step 2 give a pointwise bound of the energy density.
4. For s > 2: d/dy int xi|v|^s f <= -c int |v|^{s+1} f + C, and the flux is bounded by the dissipated moment.
5. E - P^2/j > 0: energy has to be transported at every x; this bounds int_I rho dx.
6. Dense gas is cold; collisions of the fast particles with it produce entropy at least c rho log rho. (Use (A-B)log(A/B) >= (1/2) log L (A-LB) with L a power of rho.)
7. Existence: in the variables (xi,|v|^2) the three conservation laws are linear, so a lattice has exact collisions; use a theorem for finite systems (two rest points, one hyperbolic, are joined). Truncate |xi| >= 1/n, |v| <= n; add relaxation for very hot states.
8. Bounded density: fast particles damp slow ones, so nu(f) >= c, and rho(y) <= C int K(y-y') rho(y') dy' with integrable K; combine with the integrated bound of log_+ rho dy.
9. Gaussian tails: sum the moment inequalities (Bobylev) for b|v|^2 with small b, bootstrap in b.

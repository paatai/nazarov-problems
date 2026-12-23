Curated by Paata Ivanisvili

# N028, third pass: hints for a blind reconstruction (level 2: routes, no proofs)

To be opened only after an attempt with `blind_statements_A.md` alone.

**Statement 1(a).** One direction u_0 with Omega_j(u_0) != 0 is enough. Compare R with the shifted cube R - A l(R) u_0. Use the random lattices ("good cubes") so that the shifted cube stays inside Q. Then the packing constants of w and sigma are at most
C N^2 (p = 2), and the mixed bound finishes the proof.
**Statement 1(b).** (J) implies that 0 is in the convex hull of S^{n-1} \ Z. Go from the sigma-heavy part of a cube to the w-heavy part in at most n steps in visible directions: [w]_{A_p} <= C N^{pn}. Under (J) the packing constants are <= C N.

**Statement 2.** It is enough to treat p <= 2 (duality). sigma: a core of mass 1 at the origin and mass 1/N on each of N dyadic annuli. w: narrow peaks at the points 2^{-i}u, u in Z, whose w-mass is N^p times the background. The peaks have the form
|x - 2^{-i}u|^{-alpha}, cut off at a small distance, with n < alpha < n + p. No peaks on the last C log N annuli. Target: [w]_{A_p} ~ N^{2p-1}, norm ~ N, sparse operator ~ N^2.

**Statement 3.** For a cube R look at its w-heavy part q_0. Either q_0 is seen from a sigma-heavy part (random signs, cost N^{3/2}), or sigma near R is almost concentrated on the null cone of the points that do not see q_0. In the second case show that some
|T_j(sigma)| >= c <sigma>_R on a part F(R) of positive proportion that sees q_0. This is a compactness argument; the limit measure nu >= 0 lives on a closed null set and all T_j nu are constant off this set. Mollify nu and use Uchiyama's theorem (as in the
F. and M. Riesz theorem of Brummelhuis) to see that nu = 0. The sets F(R) are disjoint: sum <sigma>_R^p w(R) <= C N^{2p} sigma(Q). Do this separately for each generation inside the principal cubes, and compare with the trivial bound [w]_{A_p} N eta^h sigma(Q);
the interpolation loses no logarithm.

**Statement 5(a),(b).** Bound the maximal function first (principal cubes, absorption of cubes with much larger averages around them or inside them). Then a sparse operator costs one logarithm more. In case (b) the limit measures need not vanish, but it suffices
that nu(B(z,r))/r^2 is unbounded as r -> 0 at the point z that is not seen. In the plane nu lives on finitely many rays from z. Expand the multiplier in 1/|xi_2| to see that the densities are polynomials; by growth they are affine. If all of them vanish at z, then nu is
homogeneous of degree 2, and the Fourier transforms of its parts all have the same sign. Express Omega_j(v) by the finite part of the integral of m_j(phi)(phi.v)^{-2} and use a maximum principle.

**Statement 6.** Let the weight depend on the number of steps in visible directions that are needed to reach x from the core: multiply w by N^p for every step. (b): small caps around the vertices of a regular simplex.

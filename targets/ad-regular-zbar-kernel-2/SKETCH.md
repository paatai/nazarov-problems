Curated by Paata Ivanisvili

# N053 (second attack): sketch of ideas

Main problem of this task: **N053** (N054 and N060 only if N053 is blocked). Started 22:24 PT, 21 December 2026.
Kernel K(z) = conj(z)/z^2, u = K*mu, C = (1/z)*mu. Known identities: dbar u = - d C, dbar C = pi mu, hence dbar^2 u = - pi d mu;
u is bianalytic off the support; mu is K-reflectionless (u = 0 on the support, in the averaged sense) iff dbar(uC) + (1/2) d(C^2) = 0.

## Idea 1 (rigidity, expected answer "no"): classify AD-regular reflectionless measures
The first pass conjectured ("ML-") that the only AD-regular K-reflectionless measures are a line and three lines at 60 degrees. That would give a negative answer by a BWGL step.
**This conjecture is false.** For a rotation invariant measure, u(z) = z^{-3} int_{|w|<|z|} (|z|^2 - 2|w|^2) dmu(w) (half weight on |w|=|z|). So rings {|w|=r_i} of mass m_i are reflectionless iff
    (1/2) m_i r_i^2 = sum_{r_j<r_i} m_j (r_i^2 - 2 r_j^2)   for all i,
and the outer rings do not act on the inner ones. With r_i = x^i and equal linear densities this is x/(1-x) - 2x^3/(1-x^3) = 1/2, solved exactly by x = ((sqrt5-1)/2)^2.
So the circles |w| = x^i, i = 0,1,2,..., with arclength, form a COMPACT AD-regular reflectionless measure (checked numerically to 1e-12). The radii may be chosen almost freely (the masses follow), so there is an infinite dimensional family.
Consequence: no proof of a negative answer by classification of blow-ups; the tangent structure is flexible.

## Idea 2 (opposite direction: example): rows of ring beads
A "bead" = such a bull's eye. Replace every circle by N small beads in a row, N -> infinity with the generation (errors of size log N / N are summable). The limit is AD-regular, purely unrectifiable (at every point and every generation it looks like nested circles), and T1 is bounded, provided that
a row of beads can be made EXACTLY reflectionless: one needs a 1-periodic measure, line-like at infinity, whose period is a bead.
In a row every bead feels the field (pi^2/3)(conj z - 2z) + ... of the others. The conj z part (angular mode k=2) is absorbed by a small deformation; the z part (mode k=4) is the difficulty (linear analysis in code_A, Toeplitz operators over the rings, one 2x2 symbol per mode).
Second requirement: the linear densities must stay bounded over the generations. A bead of mass m and radius R has density about m/(cR), so the row must be exactly solvable at R/spacing = 1/c, not only for small beads.

## Idea 3: transition measures of Huovinen type with segments
A segment has tips, and near a tip the density of a reflectionless measure must behave like a power, so tips are not AD-regular. Vertical segments in a row are exactly solvable, but the density vanishes like a square root at the tips. Not AD-regular.

## State
See the later sections (added during the run).

## 01:40 PT: a conservation law, and why rows of beads cannot work
For a reflectionless measure mu = theta H^1 on a rectifiable set with tangent direction alpha:
    dbar(u C^2) + (1/3) d(C^3) = -(2 pi^3/3) theta^2 e^{-4 i alpha} mu.
Hence for a 1-periodic reflectionless row that looks like a line of density D at infinity: < theta^2 e^{-4 i alpha} > = D^2 (mean with respect to mu over a period; alpha measured from the row).
(Numerical check: the exactly solvable row of vertical segments has mean theta^2 = 1.00000.)
So the mean square density can only grow when one passes from a line to a finer structure, and it stays the same only if all tangents are parallel or perpendicular to the line.
This kills Idea 2 (rows of beads with bounded densities) and all constructions of Huovinen type (sets that become flat along a sequence of scales).

## Idea 4 (survives): hierarchical equilibria that are never flat
Cantor type sets with cells E_w. If the net force int_{E_w} int_{E minus E_w} K(x-y) dmu dmu vanishes for EVERY cell, then the truncations T_n 1 are bounded, because the outer field has mean zero and bounded oscillation on each cell.
Unknowns per cell: positions and masses of the children. Equations per cell: zero net force on the children. Three equal masses in an equilateral triangle are an exact equilibrium for K, and with free masses the linearised system is square.
So one can try to correct the self-similar set cell by cell (fixed point in l^infinity over the tree).

## 01:45 PT: status of Idea 4 and the plan
Hierarchical equilibria (Idea 4): the outer field a z + b conj z of a cell satisfies an exact relation: H_w = a_w - 2 b_w (a_w J_w + b_w I_w) (I, J = second moments of the cell) is a bounded martingale down the tree (it is the mean of h, the density of dbar(uC^2)+(1/3)d(C^3)).
A bounded martingale converges, so far down the tree h must be constant: all children must feel the same H. This is 4N-4 real equations for 3N-3 unknowns per cell. Numerically the ternary tree works for 3 levels and breaks down afterwards.
So both directions lead to the same object: AD-regular reflectionless measures with CONSTANT h that are not lines. If there are none, the answer to N053 is "no".

Mirror lemma (proved, two lines): if T_K is bounded on L^2(mu), then the Cauchy transform is bounded from L^2(mu|H) to L^2(mu|H^c) for every half-plane H, uniformly in H, since K(w) = e^{-2 i beta}/w + O((dist(z,L)+dist(xi,L))/|w|^2) for z, xi on different sides of the line L of direction beta.

PLAN: prove
(T1) compact AD-regular reflectionless measures (rings), family;
(T2) the conservation law and h in L^infty; h = theta^2 e^{-4 i alpha} on rectifiable parts; mean value h = D^2 for rows;
(T3) if T_K is bounded and mu is not uniformly rectifiable, then some blow-up limit of mu is reflectionless, not a line, and has constant h; consequently no set of Huovinen type is an example.

## 02:05 PT: proof scheme for (T3) (all steps thought through; to be written in constructor_A.md)
Atoms m_P at the centres of David cubes of generation n inside a cube R; u, c = K- and Cauchy sums; martingale averages U_Q, C_Q; G = u c - (diagonal term); h_Q = <G>_Q - U_Q C_Q.
1. sum over the vertices of a triangle of K(x-y)c(x-z)+K(x-z)c(x-y) = 0. So h_Q is bounded, although C_Q may be unbounded.
2. h_Q is a martingale up to the drift -E[dU dC]; so sum E|dh|^2 <= C(1 + sigma V^{1/2}), sigma^2 = E|u|^2 <= C, V = E|c|^2.
3. p_K >= (3/2) c^2 on triangles with an angle >= 135 degrees, p_K >= -c^2 always; fat triangles live at non-flat places or need a total rotation; so V <= C(1 + N), N = number of non-flat scales (in the mean).
4. Compactness: if every reflectionless blow-up limit with constant h lies on a line, then N <= C(1 + sum E|dh|^2 + sigma^2).
5. So V <= C(1 + V^{1/2}), V <= C, the Cauchy transform is bounded, and mu is uniformly rectifiable (Mattila, Melnikov, Verdera).

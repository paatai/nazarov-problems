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

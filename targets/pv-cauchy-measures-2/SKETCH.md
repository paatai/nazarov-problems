Curated by Paata Ivanisvili

# N054 (principal-value Cauchy transform vanishing a.e. on the measure): sketch

Main problem of this task: **N054**, first named open point: can a complex solution without atoms have infinite upper linear density on a set of positive measure? (N060 only if this is blocked.) Written 04:44 PT, 22 December 2026.

Notation: nu complex, mu=|nu|, nu=f mu, Theta(x,r)=mu(B(x,r))/r, C_r nu(x) = truncated Cauchy integral, C_* nu = sup_r |C_r nu|.

## Ideas
1. *Counterexample on the line* (opposite direction): nu singular on R. Dead: by the ratio theorem for Cauchy integrals the positive measure |nu| would satisfy C_r mu = o(Theta), and Brownian motion conditioned to exit at a mu-point then gives a contradiction. So one expects a theorem.
2. *Duality* (the method of the earlier paper: complex -> positive by Hahn-Banach). Fails at infinite density: the dual positive measure sigma has |C sigma| <= |C nu| only, and near a point of high density |C nu| is of the size of the density on both sides of the "line". No control of C_r sigma.
3. *Direct energy argument* (survives, complete). Blow up at a point of infinite density, normalize the density to 1 at the top scale. Then C_r nu is as small as we like on a set F of almost full measure, at all scales, and f is close to 1. Stop at the first (largest) radius l(x) at which the density is A >> 1. Truncate the Cauchy kernel at a slowly varying function Phi ~ l.
   - T nu_0 = O(1) on F. So the energy int |T mu_0|^2 is O(1) + small, *if* the error T((1-f)mu_0) is small. This needs an L^2 bound for T that does not depend on the number of scales: T1 theorem of Nazarov-Treil-Volberg, and absorption, because f is close to 1 in the mean on all discs centred at F.
   - The symmetrized truncated kernel is non-negative (up to a small multiple of the variation of Phi), and on every stopped disc it contributes at least c A^2 per unit mass. This needs that mu is close to a line near stopped points: compactness, and a classification of the limits (symmetric measures of linear growth; isolated clusters of mass are excluded because F has no atoms).
   - So c A^2 <= O(1): contradiction. The upper density is finite almost everywhere off the atoms.
4. *Rectifiability at points of positive finite density*: same L^2 bound, then Menger curvature and the theorem of Leger. With the earlier theorem on points of zero density, every complex solution is a sum of atoms and of a measure g H^1 on countably many rectifiable curves.
5. *Which sets carry solutions?* s = exp( (1/2) int_E dw/(z-w) ) changes sign across E. So 2 sinh( (1/2) int_E dw/(z-w) ) is the Cauchy transform of a solution carried by E. On the line it is positive and explicit for every E of positive length. So the sets of uniqueness are exactly the purely unrectifiable sets.

## State (04:58 PT)
All steps written out in constructor_A.md and re-read line by line as a referee. Changes against the plan above: the statements cover all points at which C_r nu is bounded up to o(Theta) (tame points), and the criterion with the square (Cnu)^2 was added.
Numerical checks (code_A): positivity of the symmetrized kernel on 4 million random triples; the explicit solutions for four intervals on the line and on a curve (error 4e-7).
What is still open in N054: all weights g for a given rectifiable set E, and the sets that carry positive solutions.

## The rest of N054: what was tried, and where it stops (05:39 PT)
Not claims, only notes for a later attempt.
1. *More solutions on a given E.* For every measurable sign function e: E -> {1,-1} the function exp((1/2) int_E e(w)dw/(z-w)) also changes sign across E. So 2 sinh of this exponent is formally a solution whose density has the sign e on the line. It is not always a finite measure: for E=[-1,1], e(t)=sgn t one gets 1/(z(z^2-1)^{1/2}) up to a factor, with a non-integrable singularity at 0. The exponent 1/2 is exactly the critical one for |e|=1 (for e=1 the imaginary part of the exponent has half the range, which is why Theorem 5 works). So sign changes are possible only where E is thin; no clean condition was found.
2. *Positive solutions.* Remark 9.5(b) of constructor_A.md: none on strictly convex curves. In general positivity fixes the phase of (Cnu)^2 along E (it is -pi^2 g^2 tau^{-2}), so E must follow the trajectories of the quadratic differential (Cnu)^2dz^2. For a Cantor type set E the function (Cnu)^2 is not holomorphic near E, and the theory of trajectories does not apply. This is where a description of the carriers of positive solutions stops.
N060 was not started, and there was no new idea for the open question (Q) of N053.

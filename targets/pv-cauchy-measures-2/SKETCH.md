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

## State
All steps thought through once; the full text goes to constructor_A.md.

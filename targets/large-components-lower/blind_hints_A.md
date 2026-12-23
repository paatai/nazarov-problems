Curated by Paata Ivanisvili

# Hints for a blind reconstruction, level 2 (read only after an honest attempt at level 1)

Statements of the key lemmas for `blind_statements_A.md`, without proofs.

1. **Duality.** Almost surely exactly one of these holds: $\{f_n<0\}$ crosses $A(x;\rho,\rho')$; $\{f_n>0\}$ has a circuit in $A(x;\rho,\rho')$.
2. **Averages.** Let $\mathcal G$ be a square integrable observable that depends only on the modes of order $|m|\le M$ of $f_n$ about a point $o$ (projection of $f_n$ onto the spherical harmonics of order $|m|\le M$ about $o$), and let $G_z$ be the same observable about the point $z$. The average of $G_z$ over a disc of radius $\ell\in[\frac1n,\frac1{20}]$ has variance at most $C\frac M{n\ell}\operatorname{Var}\mathcal G$; for observables invariant under rotations about $o$ the average over the whole sphere has variance at most $\frac{2M+1}{2n+1}\operatorname{Var}\mathcal G$. (Use one variable of each chaos kernel, and for the first statement estimates for Legendre functions.) This may be used without proof at level 2: it is proved in `nodal-large-components`.
3. **Truncation.** Crossings and circuits in an annulus inside $B(o,\rho)$ are the same for $f_n$ and for its projection to $M\ge Cn\rho$ modes about $o$, outside an event of probability $Ce^{-cn\rho}$.
4. **Only one sign.** Say that only $+$ is seen from $x$ at the scale $s$ if $\{f_n<0\}$ neither crosses $A(x;s,Ks)$ nor has a circuit in it. Compare the probabilities of "only $+$" and "only $-$", and use 2 and 3 in a disc of radius $\ell\gg s$.
5. **Separation.** If $E_\pm\subset\{\pm f>0\}$ are connected, a component $\Gamma$ of $\{f=0\}$ separates them. If both have diameter at least $s$, so has $\Gamma$. If $E_+$ is a closed curve that surrounds $E_-$ inside a disc, then $\Gamma$ lies in this disc and has at least the diameter of $E_-$.
6. **Four arms.** Surround $B(x,r)$ by $m=\lceil2\pi(K+1)\rceil$ discs $\bar B(z_i,Kr)$ with $d(x,z_i)=(K+1)r$, $d(z_i,z_{i+1})\le r$, and glue neighbouring crossings.
7. **Proposition 5.** Shift $f_n$ by a multiple of $P_n(\cos d(y,\cdot))$; Gaussian correlation inequality for the event that $f_n$ is bounded on two circles.
8. **Theorem 3 (d).** Use the separating components of diameter at least $2r$ in $cr^{-2}$ disjoint discs, and cut one arc from each of them.
9. **Proposition 6.** One variable of each chaos kernel; average the projections $P_M^z$ over $z$ (for (b) only over the rotations about $o$) and use that they become multiples of the identity on each order $m$.

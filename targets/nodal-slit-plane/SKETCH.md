Curated by Paata Ivanisvili

# SKETCH: N093 (a) in the plane cut along a ray, for planar fields with a rotation symmetry

Target `nodal-slit-plane`. Started 01:10 PT, 22 December 2026; general version 01:40 PT.

**Known.** Muirhead–Rivera–Vanneuville 2023, Section 4.2 (symmetries of the square, $\kappa\to0$, plane wave included): slabs; components that meet the boundary of a half-plane or quarter-plane.

**Aim.** For every field with a rotation symmetry of order at least $3$, in particular the random plane wave: no path to infinity inside a nodal domain has bounded argument. Hence the plane cut along any ray has only bounded nodal domains.

**Idea.** An end of an unbounded nodal line is a curve to infinity. The upper limit $S^+$ of its argument, if it is finite, is well defined modulo $2\pi$, does not depend on the base point, is invariant under translations and moves with rotations. Translations are ergodic, so a translation-invariant direction is deterministic; this contradicts the rotation symmetry.

**Steps.**
1. Unbounded nodal domains have at most two ends (amenability, random spanning forest, counting). So the unbounded nodal lines are ordered like an interval of $\mathbb Z$, and at infinity their ends are ordered like two monotone sequences.
2. Comparison lemma: if two disjoint curves go to infinity, then $S^\pm(E)\le S^\pm(E')\le S^\pm(E)+2\pi$ for suitable branches. So if $S^+$ is finite for one end, it is finite for all, and it is monotone along the two sequences. Their limits give a canonical configuration $\Xi$ of at most two pairs of points on the circle, $A_-\le A_+\le B_+\le B_-\le A_-+2\pi$.
3. $\Xi$ is translation-invariant, hence deterministic, hence invariant under the given rotation by $\alpha\notin\pi\mathbb Z$. A permutation of two pairs has order at most $2$, so both pairs are invariant under the rotation by $2\alpha$. This forces $\alpha=\pm\frac\pi2$ and antipodal pairs, and then the inequalities give a contradiction. The same for $S^-$.
4. The comparison lemma transfers "infinite" from ends of nodal lines to all paths in nodal domains. A path that avoids a ray has bounded argument.
5. With a reflection symmetry one also excludes that all arguments tend to $+\infty$ (or all to $-\infty$).

**First version.** Isotropic fields only: the set of all values $S^+$ modulo $2\pi$ has countable closure, but by isotropy it is empty or dense. The version with $\Xi$ needs only one rotation.

**What it does not give.** The whole plane: the uniform spanning tree is infinite, and the winding of its branches is unbounded in both directions. Nothing for $\alpha\in\pi\mathbb Z$ (nodal strips of a fixed direction).

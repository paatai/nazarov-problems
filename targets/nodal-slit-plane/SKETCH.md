Curated by Paata Ivanisvili

# SKETCH: N093 (a) for isotropic planar fields in the plane cut along a ray

Target `nodal-slit-plane`. Started 01:10 PT, 22 December 2026. Stronger than `nodal-half-plane` for fields that are invariant under all rotations; different proof.

**Aim.** For the random plane wave: every path to infinity inside a nodal domain winds around every point infinitely often in both directions. Hence the plane cut along any ray has only bounded nodal domains.

**Idea.** An end of an unbounded nodal line is a curve to infinity. The upper limit $S^+$ of its argument, if it is finite, is well defined modulo $2\pi$, does not depend on the base point, is invariant under translations and moves with rotations. Translations are ergodic, so a translation-invariant direction is deterministic; the law is rotation-invariant, so there is no such direction.

**Steps.**
1. If there are infinitely many unbounded nodal lines, one gets a random set $\mathcal S$ of directions, and it could be dense. To exclude this: unbounded nodal domains have at most two ends (amenability argument), so the unbounded lines are ordered like an interval of $\mathbb Z$, their ends like two monotone sequences at infinity.
2. Comparison lemma: if two disjoint curves go to infinity, their arguments follow each other: $S^\pm(E)\le S^\pm(E')\le S^\pm(E)+2\pi$ for suitable branches. So $\mathcal S$ consists of the values of two bounded monotone sequences; its closure is countable, so it is not dense.
3. $0$–$1$ law for $\{\mathcal S\cap I\ne\varnothing\}$ and isotropy: $\mathcal S=\varnothing$.
4. There remains $S^+=-\infty$ (all ends turn in one direction); excluded by reflection symmetry and ergodicity.
5. The comparison lemma transfers the result from nodal lines to arbitrary paths in nodal domains.

**What it does not give.** The whole plane: the uniform spanning tree is infinite, and the winding of its branches is unbounded in both directions.

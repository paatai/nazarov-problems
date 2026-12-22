Curated by Paata Ivanisvili

# Blind statements A: constant projections together with constant chords, or constant sections, through a point

Definitions, hypotheses and conclusions only. (If you want to work without any hint, do not open the other files of this folder.)

**Definitions.** A *convex body* in $\mathbb R^3$ is a compact convex set with interior points. $S^2$ is the unit sphere, $\sigma$ its surface measure, $o$ the origin.
For $u\in S^2$: $u^\perp$ is the plane through $o$ orthogonal to $u$; $K|u^\perp$ is the orthogonal projection of $K$ on $u^\perp$; $C_u=S^2\cap u^\perp$ is the great circle with pole $u$.
A *chord of $K$ through $o$* is the intersection of $K$ with a line through $o$. $|\cdot|_2$ is the area.

**Claim 1.** Let $K\subset\mathbb R^3$ be a convex body with $o\in\operatorname{int}K$. Assume that

* all chords of $K$ through $o$ have the same length, and
* $|K|u^\perp|_2$ is the same number for all $u\in S^2$.

Then $K$ is a ball with centre $o$. (No smoothness, no symmetry and no closeness to a ball is assumed.)

**Claim 2.** Let $K\subset\mathbb R^3$ be a convex body with $o\in\operatorname{int}K$. Assume that

* $|K\cap u^\perp|_2$ is the same number for all $u\in S^2$, and
* $|K|u^\perp|_2$ is the same number for all $u\in S^2$.

Then $K$ is a ball with centre $o$.

**Claim 3.** Let $d\ge3$ and let $\varphi\in C^3(S^{d-1})$ be odd, $\varphi(-\theta)=-\varphi(\theta)$. For $u\in S^{d-1}$ let $C_u=S^{d-1}\cap u^\perp$, with its $(d-2)$-dimensional surface measure, and for $\theta\in C_u$ let $\partial_u\varphi(\theta)=\langle\nabla\varphi(\theta),u\rangle$, where $\nabla$ is the gradient on $S^{d-1}$
($u$ is tangent to the sphere at the points of $C_u$). If
$$\int_{C_u}(\partial_u\varphi)^2$$
does not depend on $u\in S^{d-1}$, then $\varphi=0$.

**Claim 4.** Let $d\ge3$, let $k$ be an integer with $\frac{d-1}2<k\le d-1$, and let $B$ be the unit ball of $\mathbb R^d$. There is $\varepsilon>0$, depending only on $d$, with the following property. Let $K\subset\mathbb R^d$ be a convex body with $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$. Assume that

* all sections of $K$ by $k$-dimensional linear subspaces have the same $k$-dimensional volume, and
* all orthogonal projections of $K$ on hyperplanes have the same $(d-1)$-dimensional volume.

Then $K$ is a ball with centre $o$. Moreover, for $k=d-1$ the hypothesis $(1-\varepsilon)B\subset K\subset(1+\varepsilon)B$ can be replaced by the following one: $K$ contains a ball with centre $o$ whose central sections have at least $\frac{4d}{(d+1)^2}$ times the $(d-1)$-dimensional volume of the central sections of $K$.

**Questions for the reader.** (a) Prove or refute each claim. (b) Do you know a source that contains Claim 1 or Claim 2? (Claim 1 is asked as a question in a survey of 2013.) (c) Which hypotheses can be weakened?

Curated by Paata Ivanisvili

# Errata and additions to NOTE_A4.md (the note is frozen, md5 2de855dbe2412ed30572b460cefdca6a)

22 December 2026.

1. **Section 7 and `code_A4/lower_table.txt`: the lower planar bound is wrong (too high) for $\rho_0>1.09$.** In `lo2` the directions $r^*$ of the farthest point were sampled at $4.5^\circ,13.5^\circ,\dots$, and the case $r^*\to0$ (the given point $A_0$ is itself almost the farthest point) was missed. Correct values (branch and bound, `code_A4/lower_cells.c`): $L(1.1)=-1.60$, $L(1.14)=-1.87$, $L(1.18)=-2.07$, $L(1.2)=-2.13$, $L(M_*)=-2.144$. The extremal curve for $1.05<\rho_0<1.2$ is close to a rectangle with the corner $A_0$; at $\rho_0=M_*$ only the rhombus is possible, $a=2M_*\ln(1/(2M_*))=-2.1439$.
For $\rho_0\le1.09$ the old table was correct and, for small $\rho_0$, too low (safe). Consequently the certificate in `certificate.txt` is superseded. A new certificate is made with the numbers of `PLANAR_INTERFACE.md`.
2. **Smaller region in (Q).** By (6.1), every supporting line of a section through $\theta$ has distance $h$ from $0$ with $h\ge\rho_0\beta(\rho_0)/\sqrt{\rho_0^2+\beta(\rho_0)^2}$: the ray orthogonal to $\theta$ leaves the strip of half-width $h$ at distance $h/\sqrt{1-h^2/\rho_0^2}\ge\beta(\rho_0)$. So $X\le\rho^2/\beta(\rho)^2$, in addition to $X\le\rho^2/\mu_*^2-1$. For $\rho=M_*$ this gives $X\le1.47$ instead of $3.68$.
3. **Simpler proof of Lemma 4.** Move the vertex $V$ along its ray from $0$. For fixed neighbours the length is convex in $|V|$, and for each $r$ the radius $\rho(r)$ of the polygon at the angle $r$ is of the form $t/(\alpha t+\gamma)$, $\alpha,\gamma\ge0$, $t=|V|$, hence concave in $t$. So $\lambda\cdot$length$-\int\rho\,W\,dr$ is convex in $|V|$ for every weight $W\ge0$, and no case distinction for the direction is needed. The region only has to be star-shaped (a bound for the radius of a vertex on each ray).
4. **A better a priori bound:** $\rho_K\ge0.62$ instead of $0.56$: Lemma M in `constructor_A4.md`.
5. **Lemma 4, last sentence** ("If the arc must in addition pass above a point $P$, then $P$ is allowed as one more vertex") is not correct as it stands: a corner on the edge through $P$, on the side of the axis, can be a local maximum along this edge. The correct statement is Proposition 2 of `PLANAR_LOWER.md` (found by its author). The rest of the lemma is correct, and the lower bound of the interface is proved there with the additional type of arcs.
6. The final text is `constructor_A4.md`.

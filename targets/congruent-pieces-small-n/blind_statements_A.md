Curated by Paata Ivanisvili

# Statements to be proved or refuted (N230, congruent convex pieces)

**Definitions.** Let $\Delta$ be a closed equilateral triangle in the plane. A *dissection of $\Delta$ into $n$ congruent convex pieces* is a representation $\Delta=T_1\cup\dots\cup T_n$, where $T_1,\dots,T_n$ are convex polygons with pairwise
disjoint interiors and any two of them are congruent. The congruence may reverse the orientation, and the pieces need not meet edge to edge: a corner of one piece may lie in the interior of a side of another piece. A convex $k$-gon has exactly $k$ corners, with interior
angles strictly between $0^\circ$ and $180^\circ$.

**Statement 1.** Let $p\ge5$ be a prime number. There is no dissection of an equilateral triangle into $p$ congruent convex pieces.

**Statement 2.** Let $n\ge2$ and suppose that there is a dissection of an equilateral triangle into $n$ congruent convex $k$-gons. Then $k\le5$, and the interior angles of the pieces, in degrees and in some order, are:

* if $k=3$: $\{60,\beta,120-\beta\}$ with $0<\beta<120$, or $\{120,\alpha,60-\alpha\}$ with $0<\alpha<60$, or one of the three sets $\{30,45,105\}$, $\{12,72,96\}$, $\{30,40,110\}$;
* if $k=4$: $\{60,120,\theta,180-\theta\}$ with $0<\theta<180$, or one of the nine sets
  $\{30,90,120,120\}$, $\{60,60,90,150\}$, $\{15,90,120,135\}$, $\{30,45,120,165\}$, $\{45,60,105,150\}$, $\{60,75,90,135\}$, $\{20,80,120,140\}$, $\{40,60,100,160\}$, $\{60,72,96,132\}$;
* if $k=5$: $\{60,120,x,y,z\}$ with $x+y+z=360$, $0<x,y,z<180$, or $\{30,90,120,135,165\}$, or $\{60,90,105,135,150\}$.

(Only the necessity of these conditions is claimed.)

**Statement 3.** There is no dissection of an equilateral triangle into $7$ congruent convex pieces. (This is the case $p=7$ of Statement 1; it can be checked separately, also by computer.)

**What may be used.** Standard theorems of geometry, algebra and number theory with exact references; finite computations in exact arithmetic with the program attached. For triangular pieces Statement 1 is known (M. Beeson, *Tiling an equilateral triangle*, arXiv:1812.07014v4) and may be quoted.

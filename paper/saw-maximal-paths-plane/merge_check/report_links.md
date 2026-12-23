Curated by Paata Ivanisvili

# Referee report: links along a curve (Sections 6.1 to 6.3)

## Verdict

The proof is correct and complete once one hypothesis is added to the definitions in Section 6.1.
As printed, the text allows that the point $\infty$ lies between $J$ and $\Omega$: $E$ is the outer component of $J$, and $\Omega$ does not surround $J$.
In this case Proposition 6.1 is false; Issue 1 gives an example.
If $\Omega$ surrounds $J$ whenever $\infty\in E$, every step holds. The other issues are corrections of wording.

**FATAL 0, MAJOR 1, MINOR 5.**

Taken to the letter, "the proposition is false" applies to the printed statement. I count Issue 1 as MAJOR because one added hypothesis repairs the statement and no step of the proof changes. The section does not say how the proposition is applied, so it must be checked there that $E$ is bounded or that $\Omega$ surrounds $J$.

## Points (a) to (f)

Here the hypothesis of Issue 1 is assumed. A *cell* is a component of the intersection of $\mathrm{int}\,\Delta_{i-1}$ with the interior of a unit square. Labels such as (e:foot) are those of the displayed formulas.

**(a) Cut condition and dem ≤ 6: right.**
If $T(\gamma^\circ)\le5$, then (H1) gives $T(\gamma^\circ)\ge T(I(\gamma))\ge\mathrm{dem}(I(\gamma))$, because the ports are different open sites of $J$.
For dem ≤ 6, let $J_B\not\subset I$. If exactly one port of $B$ is in $I$, then $J_B$ contains an end point of $I$; if both are in $I$, it contains both end points. So the number of these ports is at most the number of incidences between the two end points of $I$ and the arcs $J_B$, which is at most 4 by (e:levels). The ports $a$, $b$ add at most 2.
The statement (e:levels) is right: when two passed ports are unpaired, the later one is the last port passed, and between $p_i$ and $p_{j-1}$ only consecutive ports are paired.
The same count works on $J_i$: a point of $L_j$ lies on the arc of a remaining pair $B$ only if $J_{B_j}\subset J_B$, so for at most one such $B$.

**(b) The set $N$ and the three facts: right, with the additions in Issue 2.**
$N$ consists of cells and closed sites. It contains no open site and no inner point of an edge, and $N\cup f$ is connected.

- *First fact.* Each of the two arcs of $J_{i-1}$ between a point of $f$ and a point of $f'$ contains exactly one of $x$, $y$. The arc of $B_i$ is not contained in $I_{i-1}(\gamma)$, so this port is counted and dem ≥ 1 > 0.
- *Second fact.* The end on $\Omega$ is one open site. The end on $f$ is at most one more if it lies on $J$; otherwise (e:foot) gives at most two in $E$ and one on $J$. The total is at most 4 < 10.
- *$\overline N$ does not meet $f'$ and $\Omega$.* A common point that is not an inner point of an edge can be reached from a cell of $N$, against the first two facts. If the common point is an inner point of an edge of $f'$ or $\Omega$, then a cell of $N$ lies along this edge, and an end site of the edge can be reached. This site is also on $f'$ or $\Omega$, since the paths $L_j$ on $f'$ contain their end points.
- *Third fact, existence of $\zeta$.* True, but the text gives no reason, and a closed curve in $\overline N\cup\overline f$ could run along edges. See Issue 2.
- *Minimality.* Near each of its open sites in $\mathrm{int}\,\Delta_{i-1}$ the curve $\zeta$ runs in $N$. So each of the (at least two) arcs between them meets $N$, and an arc in $N\cup f$ from one of them to another one contains a part that has only its ends on $\zeta$ and joins two different arcs. Each of the two parts of $\zeta$ between these ends contains one of the open sites, so both new closed curves contain fewer. If neither of them separated $\Omega$ from $f'$, then $\zeta$ would not do so either, because the two curves meet in a connected set.
- *At most one point on $\overline f$.* Then $\zeta$ has at most one point on $J$ and at most 2 open sites. It separates $\Omega$ from $f'\ni a$, hence from the connected set $J\setminus\zeta$. This contradicts (H2).
- *Chords.* Let $\gamma_1,\gamma_2,\dots$ be the closures of the components of $\zeta\setminus\overline f$. If no $\gamma_j$ separated $\Omega$ from $f'$ in $\Delta_{i-1}$, then $\overline f\cup\zeta$ would not separate them, because the sets $\overline f\cup\gamma_j$ meet pairwise in the connected set $\overline f$. The separating chord has $T\le1$, and the part without $\Omega$ is the part at $f'$. So $a$, $b$ are counted and dem ≥ 2.
- *Boundary of $\mathcal V$.* The facts do give the statement. By the third fact $f'$ lies on the boundary of $\mathcal V$; no point of $f$ does, because all cells at $f$ belong to $N$. The rest consists of edges with a cell of $N$ on one side and a cell of $\mathcal V$ on the other. At $x$ the cell next to $f$ is in $N$ and the cell next to $f'$ is in $\mathcal V$. If at some site two groups of cells of $\mathcal V$ were separated by cells of $N$, then a closed curve through $\mathcal V$ and this site would separate two parts of the connected set $N\cup f$. So there is exactly one such edge at $x$ and at $y$, and there are two or none at every other site. These edges form a path from $x$ to $y$ and possibly closed lattice paths. A closed one would have $N\cup f$ on one side and $\mathcal V$ on the other, but $f$ and $f'$ are on the same side of it. So there is only the path $L_i$.

**(c) $L_i$ visits no site twice, its sites are open and lie in $\mathrm{int}\,\Delta_{i-1}$: right.**
If a closed site of $\mathrm{int}\,\Delta_{i-1}$ is in $\overline N$, then it is in $N$ and so are all cells at it. All cells at a site of $f$ are in $N$ as well. So neither is an end of an edge between $N$ and $\mathcal V$. Sites of $f'$ are not in $\overline N$. What remains are open sites of $\mathrm{int}\,\Delta_{i-1}$ and $x$, $y$. No site is visited twice by the count of edges in (b), which uses exactly the reason given in the text. $\mathcal V$ is one side of the simple closed curve $f'\cup L_i$, so $\Delta_i$ is a closed disc.

**(d) Feet, at most two open sites: right, with Issue 3.**
A foot that ends on $J$ contains in $E$ only the open site $v$. Otherwise its end is a site $v'$ of some $L_j\subset f$, because curves meet edges only in sites. A pair inside of $J_{B_j}$ would give three arcs over one point, against (e:levels). So the arc that $L_j$ has replaced is part of $J$, and the foot of $v'$ ends on $J$. This foot lies outside of $\mathrm{int}\,\Delta_j\supset\mathrm{int}\,\Delta_{i-1}$, so the two feet meet only in $v'$. Their union contains the open sites $v$, $v'$ of $E$ and no others. For the sites of $f'$ in $E$ the claim is the one for $i-1$.

**(e) The three cases of the inductive cut condition: right, with Issues 3 and 4.**
The feet lie outside of $\mathrm{int}\,\Delta_i$, and near $f'$ the discs $\Delta_i$ and $\Delta_{i-1}$ coincide. So $I$ and $I_{i-1}(\hat\gamma)$ contain the same points of $f'$, and the remaining pairs are counted in the same way.

- *No end in $L_i\setminus\{x,y\}$:* $\hat\gamma=\gamma$, and dem does not decrease from $\Delta_i$ to $\Delta_{i-1}$.
- *One end:* $T$ grows by 1 (the site $v$). Exactly one of $x$, $y$ is counted in addition, also if the other end of $\gamma$ is $x$ or $y$.
- *Two ends, disjoint feet:* $T$ and dem both grow by 2.
- *Two ends, feet not disjoint:* the closed curve has at most $T(\gamma^\circ)+3$ open sites and at most one point on $J$. The two parts of $\mathrm{int}\,\Delta_i\setminus\gamma$ lie on different sides of it, so it separates $f'\ni a$ from $\Omega$. By (H2) $T(\gamma^\circ)\ge7>6\ge\mathrm{dem}_i(I)$.

**(f) Paths to $\Omega$: right, if the region between $J$ and $\Omega$ is bounded (Issue 1).**
Edges between sites of $\mathrm{int}\,\Delta$ do not cross $J_m$, so all neighbours of $V$ lie in $\Delta$.

- *Existence of $\zeta$.* Let $Y$ consist of $V$ and of all edges at its sites, without the ends outside of $V$. Take a thin open neighbourhood of $Y$ in $\mathrm{int}\,\Delta$ that narrows to a point at each neighbour of $V$ outside of $V$, and the component of the complement of its closure that contains the outside of $\Delta$. Both sets are connected, so the boundary of this component is connected and passes through no site twice. It is a closed curve in $\Delta$, it meets $J_m$ only in sites, and its sites are neighbours of $V$ outside of $V$.
- *Sites of $\zeta$.* An open site of $\zeta$ in $\mathrm{int}\,\Delta$ outside of $Z$ would belong to $V$. A site of $\{a,b\}\setminus Z$ on $\zeta$ would have a neighbour in $V$. Both are excluded.
- *$r\le1$.* Then $\zeta$ has at most 2 open sites, against (H2).
- *$r\ge2$.* If $\zeta$ met $\Omega$, the common point would be the site of $Z$, and (e:foot) would give an arc with at most 4 open sites. The side of $\zeta$ that contains $\Omega$ has all common points of $\zeta$ and $J_m$ on its boundary, and it lies on one side of each $\gamma_j$. So $I_m(\gamma_j)$ contains none of these points, and the parts cut off by different $\gamma_j$ are disjoint. Hence the $r$ arcs $I_m(\gamma_j)$ are the $r$ components of $J_m\setminus\zeta$. The chain of inequalities is right, because $|Z|\le1$.
- *Disjointness.* It follows from $L_i\setminus\{x,y\}\subset\mathrm{int}\,\Delta_{i-1}\setminus\mathrm{int}\,\Delta_i$.

## Issues

### Issue 1 (MAJOR): the point $\infty$ may lie between $J$ and $\Omega$

*Example.* $J$ passes through the boundary sites of the square $[-10,10]^2$ and runs inside of the square between consecutive ones. $E$ is the outer component, so $\infty\in E$. $\Omega$ is the boundary of $[-10,10]\times[100,120]$.

- Open on $J$: only $p=(0,10)$ and $q=(0,-10)$.
- Closed in $E$: exactly the sites $(k,0)$ with $|k|>10$.
- Pieces: $x_0=(0,9)$, $p$ and $x_1=(0,-9)$, $q$.

*(H1) holds.* The line from $p$ up to $(0,100)$, and the line from $q$ down to $\infty$ and from there down to $(0,120)$, join $p$ and $q$ with $\Omega$ in $E\cup J$. They are disjoint, and all their sites are open. If a chord cuts off $p$ or $q$, it must cross the line of this port. It does so in a site, because the lines consist of edges and a curve lies in the plane and so does not pass through $\infty$. So $T(I(\gamma))\le T(\gamma^\circ)$ for every chord.

*(H2) holds.* An arc from $J$ to $\Omega$ has a site in each of the rows $11,\dots,99$, and these rows are open. For a closed curve as in (H2), $J$ or $\Omega$ (up to common points) is inside of it. In the first case it meets the 19 half-lines $\{k\}\times[10,\infty)$, $|k|\le9$, at most once on $J$, so it has at least 18 open sites. In the second case it meets the 21 half-lines $\{k\}\times[120,\infty)$, $|k|\le10$, so it has at least 21.

*The conclusion fails.* All sites of $E$ in the row $0$ are closed. So no open path in $E$ leads from $q$ to $p$ or to $\Omega$, and there is no path from $x_1$ to $\Omega$ as in (ii).

*Where the proof fails.* Here $m=0$, $Z=\{p\}$, and $V$ is the set of the open sites of $E$ above the row $0$. Its boundary runs to $\infty$ along the two half-lines of closed sites. So the sentence "By planar duality there is a closed curve $\zeta$ in $\Delta$ along the boundary of $V$ ..." is wrong. For the same reason, if $N$ is unbounded, the closed curve $\zeta$ in the third item need not exist, and the boundary of $\mathcal V$ need not contain a finite path $L_i$.

*Repair.* Two additions.

OLD:
```
and let $\Omega$ be a closed path in $E$ whose sites are open.
```
NEW:
```
and let $\Omega$ be a closed path in $E$ whose sites are open. If $\infty\in E$, we suppose that $\Omega$ surrounds $J$. So in both cases the part of $E\setminus\Omega$ between $J$ and $\Omega$ is bounded, and it contains only finitely many sites.
```

OLD:
```
except for its end on $f$ and contains no open site in $\inn\Delta_{i-1}$.
```
NEW:
```
except for its end on $f$ and contains no open site in $\inn\Delta_{i-1}$. The set $N\cup f$ is connected and does not meet $\Omega$. So $N$ lies between $J$ and $\Omega$, and it is bounded.
```

If $J$ and $\Omega$ side by side are needed, the hypothesis that only finitely many sites are closed also suffices: then $N$ is bounded, and the curve $\zeta$ in the last paragraph has finitely many sites.

### Issue 2 (MINOR): third item, curves along edges and along $f$

By definition a curve meets the edges only in sites, and (e:cuti) is known only for such chords. But $\overline N$ and $\overline f$ contain edges. The existence of $\zeta$ needs a reason that respects this, and so does the additional arc. Moreover $\zeta$ can have a segment in common with $f$; then its points on $\overline f$ do not divide it into chords.

OLD:
```
Then there is a closed curve $\zeta$ in this set that separates $\Omega$ from $f'$.
```
NEW:
```
Then there is a closed curve $\zeta$ in this set that separates $\Omega$ from $f'$. Indeed, the component of the complement of this set that contains $\Omega$ is bounded by edges of the lattice, and on the other side of each of these edges there is a part of a unit square that belongs to $N$. These edges contain a closed lattice path that separates $\Omega$ from $f'$, and we move its edges, with fixed ends, a little into $N$.
```

OLD:
```
two of these arcs are joined by an arc in $N\cup f$ that has only its ends on $\zeta$.
```
NEW:
```
two of these arcs are joined by an arc in $N\cup f$ that has only its ends on $\zeta$; instead of along an edge on $f$ it runs in $N$ next to this edge.
```

OLD:
```
Otherwise the points of $\zeta$ on $\overline f$ divide $\zeta$ into chords, and one of these chords separates $\Omega$ from $f'$.
```
NEW:
```
Otherwise the components of $\zeta\setminus\overline f$ are chords without their end points, and one of these chords separates $\Omega$ from $f'$.
```

### Issue 3 (MINOR): a foot must have only its end on $f$

As printed, a foot may have several points on $f$, among them open sites. Then $\hat\gamma$ is not a chord, and "at most one point on $f$" in the last case can be wrong. The definition of $N$ gives the stronger property.

OLD:
```
by an arc $\varphi_v$ that lies in $N\cup f$ except for $v$.
```
NEW:
```
by an arc $\varphi_v$ that lies in $N$ except for its two ends.
```

### Issue 4 (MINOR): $\hat\gamma$ is not always a chord

If both ends of $\gamma$ are in $L_i\setminus\{x,y\}$ and their feet meet, then $\hat\gamma$ is not a chord and $I_{i-1}(\hat\gamma)$ is not defined. The text treats this case separately, but only after it has used $\hat\gamma$ in general. Also, "the first three cases" can be read as the three items of the list.

OLD:
```
by the feet of those of the points $v$, $v'$ that belong to $L_i\setminus\{x,y\}$.
```
NEW:
```
by the feet of those of the points $v$, $v'$ that belong to $L_i\setminus\{x,y\}$. Here we suppose that the feet are disjoint if both points belong to $L_i\setminus\{x,y\}$; the other case is treated at the end of the list.
```

OLD:
```
In the first three cases \eqref{e:cuti} follows from the same inequality for $\Delta_{i-1}$.
```
NEW:
```
In all cases except for the last one, in which the feet are not disjoint, \eqref{e:cuti} follows from the same inequality for $\Delta_{i-1}$.
```

### Issue 5 (MINOR): $J_i$ is not a curve in the sense of Section 6.1

$J_i$ contains the edges of $L_i$. The chords of $\Delta_i$, however, must be curves in the sense of Section 6.1: the proof uses that their ends on $L_i$ are sites.

OLD:
```
The boundary $J_i$ of $\Delta_i$ is a closed curve that arises from
```
NEW:
```
The boundary $J_i$ of $\Delta_i$ is a closed curve in the usual sense (it contains the edges of $L_i$) that arises from
```

OLD:
```
Chords of $\Delta_i$ are defined as above, with $J_i$ and $\inn\Delta_i$ in place of $J$ and $E$,
```
NEW:
```
Chords of $\Delta_i$ are defined as above, with $J_i$ and $\inn\Delta_i$ in place of $J$ and $E$; they still meet the edges of the lattice only in sites,
```

### Issue 6 (MINOR): pieces with one site

A path may consist of one site. If the piece of $x_0$ is the single site $x_0$ outside of $E\cup J$, then its component does not have two ports. Also (ii) fails: no edge leads from $x_0$ into $E$, because $J$ does not cross edges. The text excludes this case only if the two equal ends of such a path are counted twice.

OLD:
```
with the exception of either no end or of two ends $x_0$, $x_1$ that belong to two different pieces.
```
NEW:
```
with the exception of either no end or of two ends $x_0$, $x_1$ that belong to two different pieces; the other end of each of these two pieces is on $J$.
```

## Test by computer

The construction of the proof was run literally on 3572 random configurations with (H1) and (H2). $E$ was the outer or the inner component, with a bounded region between $J$ and $\Omega$. $J$ had horizontal, vertical and diagonal steps, and the closed sites were random. With random pairings of the ports by the pieces this gave 42864 runs and 78832 steps from $\Delta_{i-1}$ to $\Delta_i$. In 13317 steps $f$ contained edges of earlier links, and dem = 6 occurred.

In every run the following held: the three facts on $N$, the statement on $L_i$ (one open path without repeated sites, inside of $\mathrm{int}\,\Delta_{i-1}$), (e:foot), (e:cuti), and the existence of the two final paths. Without (H1) or without (H2) the checks of (e:cut), of the first two facts and of the final paths fail in part of the runs, so these checks can detect errors. The test supports the derivation above; it does not replace it.

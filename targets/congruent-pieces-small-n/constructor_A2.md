Curated by Paata Ivanisvili

# N230, second part — No congruent convex pentagons for any $n$; no $2p$ congruent convex pieces (in particular not $14$)

Problem N230, constructor A, continuation of `constructor_A.md` (frozen; its notation and lemma numbers are used here). Begun 08:15 PT, this version 09:15 PT, 22 December 2026.

**Status: PROVED.** (1) An equilateral triangle cannot be dissected into congruent convex pentagons, for any number of pieces. (2) For every prime $p\ge5$ it cannot be dissected into $2p$ congruent convex pieces. With Claim 1 of `constructor_A.md` (primes $p\ge5$) all six values $n\le20$ that are undecided on the sheet,
$7,11,13,14,17,19$, are impossible with convex pieces. Reflected copies are allowed and the pieces need not meet edge to edge. The proofs in this file are by hand; they use Claim 2 of `constructor_A.md` (possible angles; for pentagons it is computer-assisted) and, for three sets of angles of quadrilaterals, the exact computations of its Sections 7.2 and 7.3.
*Not claimed:* anything about pieces that are not convex.

**Relation to the first part.** Section 2 below can replace Section 8 of `constructor_A.md` (only some formulas are quoted from there: the geometry and the types of vertices in 8.1 and the closing equations). Then the proof of Claim 1 needs neither Lemma 8.5 nor the inequality (8.7).

## Claims

> **Definitions.** Let $\Delta$ be a closed equilateral triangle. A *dissection of $\Delta$ into $n$ congruent convex pieces* is a representation $\Delta=T_1\cup\dots\cup T_n$ by convex polygons with pairwise disjoint interiors, any two of which are congruent; reflections are allowed, and the pieces need not meet edge to edge. A convex $k$-gon has
> exactly $k$ corners, with angles strictly between $0^\circ$ and $180^\circ$.
>
> **Claim 4.** For no $n$ is there a dissection of an equilateral triangle into $n$ congruent convex pentagons. So congruent convex pieces of an equilateral triangle have at most four sides.
>
> **Claim 5.** Let $p\ge5$ be a prime number. There is no dissection of an equilateral triangle into $2p$ congruent convex pieces.
>
> **Claim 6 (by-products).** (a) For no $n$ is there a dissection into congruent quadrilaterals with the angles $\{40,60,100,160\}$, $\{60,60,90,150\}$, or $60,150,30,120$ in this cyclic order (degrees). (b) If $n\equiv2\pmod 4$, there is no dissection into congruent quadrilaterals with the angles $60,\theta,120,180-\theta$ in this
> cyclic order, $\theta\notin\{30,60,80,90,100,120,150\}$, and none into congruent triangles with the angles $60,\beta,120-\beta$ or $120,\alpha,60-\alpha$, where $\alpha,\beta$ are irrational multiples of $180^\circ$.

**Corollary.** For $n\le20$ an equilateral triangle can be divided into $n$ congruent convex pieces if $n\in\{1,2,3,4,6,8,9,12,16,18\}$, and it cannot if $n\in\{5,7,10,11,13,14,17,19\}$. (The numbers $15$ and $20$ are not decided here for convex pieces.)

## Claim ledger

| claim | status |
|---|---|
| Claim 4 | [proved]; by hand from Lemma 4.3 of `constructor_A.md`, hence from Proposition 3.3 there (exact linear programming) |
| Claim 5, triangles | [proved], uses a theorem of Laczkovich (list of the possible triangles) |
| Claim 5, quadrilaterals | [proved], uses Claim 1 (for trapezoids $60,60,120,120$ only, Section 6.1), Proposition 3.2 (by hand) and the exact computations of Sections 7.2, 7.3 of `constructor_A.md` for $\{20,80,120,140\}$, $\{15,90,120,135\}$, $\{30,45,120,165\}$ |
| Claim 6 | [proved] by hand |
| controls (Section 5) | [numerical / exact enumeration], not used |

**Idea.** For pentagons the piece at a corner of $\Delta$ and its neighbours are forced; after at most five pieces a corner with a large angle would have to lie in the interior of a side of another piece, or two angles do not match, or a piece would leave $\Delta$. For $n=2p$ the numbers $N$, $P$, $R$ of the first part satisfy parity conditions: for generic quadrilaterals $N_1N_{-1}=6p$ with two even
factors is impossible, and in the other cases reduction modulo $p$ shows that each side of $\Delta$ contains at least $p$ sides of pieces, or that all pieces have the same type.

## 1. Conventions

Notation as in `constructor_A.md`: corners $1,\dots,k$ of $Q$ with the angles $\alpha_j$ (degrees), side $j$ from the corner $j$ to the corner $j+1$, lengths $s_j$; half vertices (sum $180$), full vertices (sum $360$), walls (1.2). A corner of $Q$ is *low* if it occurs at some half vertex or at some corner of $\Delta$; we say that an angle is low if a corner with this angle is low. We write the type of a vertex as the collection of its
angles. The following facts are used all the time.

(1.a) If a side of a piece lies on $\partial\Delta$, both of its ends are low. If one piece fills a corner of $\Delta$, both of its sides at this corner lie on $\partial\Delta$.

(1.b) Let two pieces $T,T'$ have corners at the same point $V$, and let a side of $T$ and a side of $T'$ start at $V$ in the same direction (from the two sides of a line). If the side of $T$ is shorter than that of $T'$, then its other end lies in the relative interior of the side of $T'$; so it is a half vertex, and the corner of $T$ at this end is low.

(1.c) A wall ends at a vertex $v$ if $v\in\partial\Delta$, or if $v$ is a full vertex, or if $v$ is an inner half vertex and the flat side at $v$ does not lie along the wall. If a side $j$ of $T$ does not lie on $\partial\Delta$ and has both ends at such places, then the wall that contains it consists on one side of this side $j$ only, and on the other side of complete sides of pieces with the total length $s_j$.
At an interior vertex of this wall, $T$ is flat, so it is a half vertex.

The formulas quoted from Sections 6.1–6.4, 7.1 and 8.1–8.4 of `constructor_A.md` (closing equations, areas, linear forms, types of vertices) do not depend on the number $n$.

## 2. Pentagons (proof of Claim 4)

Pieces with six or more sides are impossible by Lemma 1.1. Suppose that $\Delta$ is dissected into congruent convex pentagons. By Lemma 4.3 the angles are, in cyclic order (up to reflection), those of one of the cases (P1)–(P4) there. In (P1)–(P3) all angles are $\ge60$, so exactly one piece $T$, with an angle $60$, fills a given corner $C_0$ of $\Delta$.

**2.1 Case (P1): $120,60,60,y,z$ with $y+z=300$, $120<y,z<180$.** Call the corners $A,B,B',Y,Z$; the sides are $s_1=AB$, $s_2=BB'$, $s_3=B'Y$, $s_4=YZ$, $s_5=ZA$. By the geometry in 8.1 of `constructor_A.md` (extend $B'Y$ and $AZ$ to their intersection $O$; the angle at $O$ is $120$ and $ABB'O$ is a trapezoid with $|AB|=|B'O|$)
$$s_2=s_1+s_5+|ZO|,\qquad s_4<|YO|+|ZO|<s_1+|ZO|<s_2,\qquad\text{so } s_2>s_1,\ s_2>s_4,\ s_2>s_5 .$$
$Y$ and $Z$ are not low ($180-y,180-z<60$). So the half types are $\{60,60,60\}$ and $\{60,120\}$. A full vertex with a corner $Y$ or $Z$ has two corners from $\{Y,Z\}$ and one angle $60$ (8.1; two corners $Y$ or two corners $Z$ are possible only for $y=z=150$).

$T$ fills $C_0$ with its corner $B$, not $B'$, since the side $3$ ends at $Y$. The end $A$ of its side $1$ is at a half vertex $V_A\in\partial\Delta$ of the type $\{120,60\}$. Let $W$ be the wall that contains the side $5$ of $T$. By (1.c) (ends $V_A\in\partial\Delta$ and the full vertex $V$ at the corner $Z$ of $T$) its other side consists of complete sides with the total length $s_5$. The
first one starts at $V_A$ with an angle $60$ of a piece $U$. It is not a side $2$, as $s_2>s_5$; so it is a side $1$ (from $B$ to $A$) or a side $3$ (from $B'$ to $Y$).

*It is not a side $1$.* Otherwise it ends with the angle $120$; it does not end at $V$, where there is no angle $120$. So it ends at a half vertex of the type $\{120,60\}$, and the next side on $W$ belongs to a piece $U'$ with an angle $60$ there; it is again a side $1$ or $3$, because $s_2>s_5$. The other side of $U'$ at this corner ($B$ or $B'$) is therefore its side $2$, and it starts
at the same point and in the same direction as the side $5$ of $U$ (from $A$ to $Z$). As $s_5<s_2$, by (1.b) the corner $Z$ is low. Contradiction.

So the side of $U$ on $W$ is a side $3$. Its end $Y$ is not low, so it is at $V$. At $V$ there are the corner $Z$ of $T$, the corner $Y$ of $U$, and a corner $B$ or $B'$ of a third piece $X$, which lies between the side $4$ of $T$ and the side $4$ of $U$. One of the two sides of $X$ at this corner is its side $2$; it starts at $V$ in the same direction as the side $4$ of $T$ or of $U$. Since
$s_4<s_2$, by (1.b) $Y$ or $Z$ is low. Contradiction.

**2.2 Case (P2): $60,90,120,150,120$.** From the closing equations (8.3 of `constructor_A.md`) $s_1=s_4+\frac12(\sqrt3s_3+s_5)$ and $s_2=\frac12(\sqrt3s_5-s_3)$. The angle $150$ is not low; the half types are $\{60,60,60\},\{60,120\},\{90,90\}$; a full vertex that contains $150$ and $120$ has the type $\{150,120,90\}$. We have $s_1>s_4$.

$T$ fills $C_0$ with its corner $1$, and its sides $1$ and $5$ lie on $\partial\Delta$. At the corner $5$ of $T$, a half vertex $\{120,60\}$ on $\partial\Delta$, there is a corner $1$ of a piece $U$. By (1.c) the wall $W$ of the side $4$ of $T$ (from there to the full vertex $V$ at the corner $4$ of $T$) has on its other side complete sides with the total length $s_4$. The first one is the side
$1$ or $5$ of $U$; $s_1>s_4$, so it is the side $5$, from the angle $60$ to the angle $120$. Suppose that it does not end at $V$. Then it ends at a half vertex $\{120,60\}$, and the next side on $W$ is again the side $5$ of a piece $U'$ with its corner $1$ at this point; the side $1$ of $U'$ starts there in the same direction as the side $4$ of $U$ (from the corner $5$ to
the corner $4$). As $s_4<s_1$, the angle $150$ is low, a contradiction. So the side $5$ of $U$ ends at $V$, and $s_4=s_5$.

At $V$ there are the angle $150$ of $T$, the angle $120$ of $U$ and hence a corner $2$ (angle $90$) of a piece $X$, between the side $4$ of $U$ and the side $3$ of $T$. The side $1$ of $X$ does not lie along the side $4$ of $U$, since $s_1>s_4$ and $150$ is not low. So it lies along the side $3$ of $T$. From $s_4=s_5$ and $s_2>0$ we get $s_5>s_3/\sqrt3$ and $s_1=\frac32s_5+\frac{\sqrt3}2s_3>\sqrt3s_3$.
So the corner $3$ of $T$ (angle $120$) lies in the interior of the side $1$ of $X$, at a half vertex $V'$ of the type $\{120,60\}$. Now consider the side $2$ of $T$. It goes from the corner $2$ of $T$, at a half vertex $\{90,90\}$ on $\partial\Delta$, to $V'$. By (1.c) the other side of its wall consists of complete sides with the total length $s_2$; it starts with an angle $90$, i.e. with a corner $2$, and ends
at $V'$ with an angle $60$. The first side is a side $1$ or $2$; $s_1=\frac32s_5+\frac{\sqrt3}2s_3>s_2$, so it is a side $2$; it has the full length $s_2$ and ends at $V'$ with the angle $120$. Contradiction.

**2.3 Case (P3): $60,90,150,120,120$.** From the closing equations $s_1=s_4+\frac12(s_3+s_5)$ and $s_2=\frac{\sqrt3}2(s_5-s_3)$; so $s_5>s_3$, $s_1>s_3$ and $s_1>s_4$. The angle $150$ is not low, and the half types are as in 2.2.

$T$ fills $C_0$ with its corner $1$, and its sides $1$ and $5$ lie on $\partial\Delta$. The corner $2$ of $T$ is at a half vertex $\{90,90\}$ on $\partial\Delta$; the other angle $90$ is the corner $2$ of a piece $T'$, and its side on $\partial\Delta$ is not the side $2$, which ends at $150$. So the sides $2$ of $T$ and $T'$ start at the same point in the same direction; they have the same other end $V$, where
two angles $150$ and therefore one angle $60$ meet. The piece $X$ with this angle $60$ (corner $1$) lies between the sides $3$ of $T$ and $T'$. Its sides at this corner have the lengths $s_1,s_5>s_3$. So the corner $4$ of $T$ (angle $120$) is at a half vertex $V'$ of the type $\{120,60\}$ in the interior of a side of $X$.
The side $4$ of $T$ goes from $V'$ to the corner $5$ of $T$, at a half vertex $\{120,60\}$ on $\partial\Delta$. By (1.c) no side along its other side is longer than $s_4$. Let $U$ be the piece with the angle $60$ (corner $1$) at $V'$. It lies between the side $4$ of $T$ and the line of the side of $X$. Since $s_1>s_4$, its side $5$ lies along the side $4$ of $T$, and its side
$1$ starts at $V'$ on the line of $X$ and forms the angle $60$ with the side $4$ of $T$. At the other end of the side $4$ of $T$ the side of $\Delta$ also forms the angle $60$ with it. So these two lines and the side $4$ of $T$ form an equilateral triangle, and the side $1$ of $U$, starting at $V'$, reaches $\partial\Delta$ after the length $s_4<s_1$. So $U$ is not contained in $\Delta$. Contradiction.

**2.4 Case (P4): $a,b,c,d,e=30,90,120,135,165$.** Recall from the proof of Lemma 4.3: the corner type is $\{a,a\}$; the half types are $\{a^6\},\{a^3,b\},\{b,b\},\{a,a,c\}$; $d$ and $e$ are not low, and they occur at full vertices of the types $\{e,e,a\},\{e,d,a,a\},\{d,d,b\},\{d,d,a^3\}$ only. In particular *no vertex contains $c$ together with $d$ or $e$.* We write $|ab|$ for the length of the side between $a$ and $b$.
Let $T_1,T_2$ be the two pieces at a corner $C_0$ of $\Delta$; each has one of its two sides at $a$ on $\partial\Delta$ and the other one on the bisector.

*Orders $(a,b,d,e,c)$ and $(a,b,e,d,c)$.* Let $x=e$ in the first and $x=d$ in the second case; so the corner $c$ is between the sides $ca$ and $cx$, and $x$ is not low. The closing equations are (8.4 of `constructor_A.md`)
$$|ca|=2|bd|+\sqrt2|de|+|ec|,\ |ab|=\tfrac{\sqrt2}2|de|+\tfrac{\sqrt3}2(|ec|+|ca|);\qquad\text{resp. } |ca|=2|be|+2\cos15^\circ|de|+|dc|,\ |ab|=\sin15^\circ|de|+\tfrac{\sqrt3}2(|dc|+|ca|).$$
So $|ca|>|cx|$ and $|ab|>|cx|$. By (1.b): *(i) at the vertex at the corner $c$ of a piece $T$, no side $ab$ or $ca$ of another piece starts in the same direction as the side $cx$ of $T$; so the piece next to $T$ across the side $cx$ does not have its corner $a$ there.* Suppose that $c$ is at a vertex on $\partial\Delta$. Its type is $\{a,a,c\}$, the side $cx$ of $T$ does not lie on $\partial\Delta$ as
$x$ is not low, and so the next piece across $cx$ has its corner $a$ there. This contradicts (i). So $c$ does not occur on $\partial\Delta$, and the sides of $T_1,T_2$ on $\partial\Delta$ are their sides $ab$. Their sides $ca$ lie on the bisector; they start at $C_0$ and have the same other end $V\notin\partial\Delta$, where two angles $c$ meet. As $120+120>180$, $V$ is a full vertex, and the sides $cx$ of $T_1$ and $T_2$
bound the remaining angle $120$, which is filled by one $c$, by $b$ and $a$, or by four $a$. In the last two cases a corner $a$ is next to $T_1$ or $T_2$ across a side $cx$, against (i). In the first case the sides of the third piece at $V$ are its sides $ca$ and $cx$, and its side $ca$ lies along the side $cx$ of $T_1$ or $T_2$, against (i).

*Order $(a,b,e,c,d)$.* The closing equations are $|ab|=\sin15^\circ|ec|+\cos15^\circ|cd|+\frac{\sqrt3}2|da|$ and $|da|=2|be|+2\cos15^\circ|ec|+2\sin15^\circ|cd|$. So $|da|>|ec|$, $|ab|>\frac{\sqrt3}2|da|>\sqrt3\cos15^\circ|ec|>|ec|$ and $|ab|>(\cos15^\circ+\sqrt3\sin15^\circ)|cd|>|cd|$. Since $d$ is not low, the sides $da$ of $T_1,T_2$ lie on the
bisector, and they have the same other end $V$, a full vertex of the type $\{d,d,b\}$ or $\{d,d,a^3\}$. Let $X$ be the piece next to $T_1$ across its side $dc$ at $V$. Its side $S_X$ that starts at $V$ in the direction of the side $dc$ of $T_1$ is $ab$, $be$ or $ad$. It is longer than $|cd|$: for $ab$ this was shown; the other ends of $be$ and $ad$ are not low, so by (1.b) these sides are not
shorter than $|cd|$, and they are not equal to it, since no vertex contains $c$ and one of $d,e$. So the corner $c$ of $T_1$ lies in the interior of $S_X$, at a half vertex of the type $\{a,a,c\}$. The side $cd$ of $T_1$ lies along $S_X$; so across the side $ce$ of $T_1$ there is a corner $a$ of a piece, and one of its sides $ab$, $ad$ starts there in the same direction as the side $ce$ of $T_1$.
Both are longer than $|ec|$, so $e$ is low by (1.b). Contradiction.

*Order $(a,b,d,c,e)$.* The closing equations are $|ab|=\frac{\sqrt2}2|dc|+\cos15^\circ|ce|+\frac{\sqrt3}2|ea|$ and $|bd|=\sin15^\circ|ce|+\frac12|ea|-\frac{\sqrt2}2|dc|>0$. Since $e$ is not low, the sides $ea$ of $T_1,T_2$ lie on the bisector and end at a full vertex $V$ of the type $\{e,e,a\}$. The third piece $X$ has its corner $a$ at $V$; its sides $ae$ and $ab$ lie along the sides $ec$ of $T_1$ and $T_2$;
let $ae$ lie along the side $ec$ of $T_1$ (otherwise exchange $T_1,T_2$). As before, $|ea|\ge|ce|$ because $e$ is not low, and $|ea|\ne|ce|$ because no vertex contains $c$ and $e$. So the corner $c$ of $T_1$ lies in the interior of the side $ae$ of $X$, at a half vertex $V'$ of the type $\{c,a,a\}$; the side $ce$ of $T_1$ lies along the side of $X$, so next to $T_1$, across its side $cd$, there is a corner $a$
of a piece $X'$, and then a corner $a$ of a piece $X''$, which has a side along the side $ae$ of $X$.
The side of $X'$ along the side $cd$ of $T_1$ is $ab$ or $ae$, and it is not longer than $|cd|$, because $d$ is not low. It is not $ab$: otherwise $(1-\frac{\sqrt2}2)|dc|\ge\frac{\sqrt3}2|ea|$, so $|ea|<0.34\,|dc|$, but $\frac{\sqrt2}2|dc|<\sin15^\circ|ce|+\frac12|ea|<0.76\,|ea|$. So it is $ae$, and $|ea|=|dc|$, because $e$ is not low.
The side $ae$ of $X$ goes from the full vertex $V$ to a full vertex, as $e$ is not low. By (1.c) the other side of its wall consists of complete sides with the total length $|ea|$. The first one is the side $ec$ of $T_1$, and the second one is the side $ab$ or $ae$ of $X''$, starting at $V'$. It is shorter than $|ea|$, so it is $ab$; but $|ab|>\frac{\sqrt2}2|dc|+\frac{\sqrt3}2|ea|>|ea|$. Contradiction.

This proves Claim 4. $\square$

## 3. Quadrilaterals that never occur (proof of Claim 6(a))

**3.1 $60,150,30,120$.** By 6.3 of `constructor_A.md`, up to scaling, $s=(x,\sqrt3,x+1,1)$ and by (2.4) $L=N/\sqrt3$ with an integer $N$; $L^2=nA(s)=n(2x+1)$ shows that $x$ is rational. (These formulas hold for every $n$.) Let a side $S$ of $\Delta$ contain $\nu_j$ sides $j$: $\nu_1x+\nu_2\sqrt3+\nu_3(x+1)+\nu_4=\frac N3\sqrt3$, so $\nu_1x+\nu_3(x+1)+\nu_4=0$ and $\nu_1=\nu_3=\nu_4=0$. So $S$ consists of sides
$2$ with the ends $150$ and $30$. The angle $150$ does not occur at a corner of $\Delta$, so the first side starts with $30$ and ends with $150$; at a half vertex $150$ is followed by $30$; so the last side ends with $150$ at a corner of $\Delta$. Contradiction.

**3.2 $\{60,60,90,150\}$.** The angle $150$ is not low, the corner type is $\{60\}$, and by (1.a) the piece $T$ at a corner $C_0$ of $\Delta$ has an angle $60$ whose neighbours are not $150$. In the order $60,90,60,150$ there is no such angle. Let the order be $60,60,90,150$; so $T$ has its corner $2$ at $C_0$, and its sides $1$ and $2$ lie on $\partial\Delta$. By 7.1 of `constructor_A.md`
$s=(2x-y,\,x,\,\sqrt3(x-y),\,y)$, so $x>y$ and $s_1,s_2>s_4$. The corner $1$ of $T$ is at a point $V_1\in\partial\Delta$, not at a corner of $\Delta$, since otherwise the side $4$, which ends at $150$, would lie on $\partial\Delta$. The corner $3$ of $T$ is at a half vertex $\{90,90\}$ on $\partial\Delta$; the other piece $T'$ there has its side $2$ on $\partial\Delta$, not its side $3$. So $T$ and $T'$ have the whole side $3$ in
common, and at its other end $V$ two angles $150$ and one angle $60$, of a piece $X$, meet. The side $4$ of $T$ goes from $V$ to $V_1\in\partial\Delta$; by (1.c) the other side of its wall consists of complete sides with the total length $s_4$, and the first one belongs to $X$ and starts with the angle $60$. It is not a side $1$ or $2$; so it is a side $4$, and it ends at $V_1$ with the
angle $150$. But $150$ is not low. Contradiction.

**3.3 $\{40,60,100,160\}$.** By Lemma 4.1 the order is $60,40,160,100$. The corner type is $\{60\}$, the half types are $\{40^3,60\},\{60^3\},\{40,40,100\}$, and $160$ is not low. The closing equations are $s_4\sin60^\circ=s_2\sin40^\circ+s_3\sin20^\circ$, $s_1=s_2\cos40^\circ+s_3\cos20^\circ+\frac12s_4$; since $\cos40^\circ+\frac{\sin40^\circ}{2\sin60^\circ}>1.13$ and
$\cos20^\circ+\frac{\sin20^\circ}{2\sin60^\circ}>1.13$, $s_1>s_2$ and $s_1>s_3$. The piece $T$ at $C_0$ has its corner $1$ there, and its sides $1$ and $4$ lie on $\partial\Delta$. At its corner $4$ (angle $100$) there is a half vertex $\{100,40,40\}$ on $\partial\Delta$. The side $3$ of $T$ goes from there to the full vertex $V$ at its corner $3$. By (1.c) the other side of its wall consists of complete sides with
the total length $s_3$, and the first one belongs to a piece $U$ with its corner $2$ (angle $40$). It is not the side $1$; so it is the side $2$, and since $160$ is not low, it ends at $V$. At $V$ there are two angles $160$ and one angle $40$, the corner $2$ of a piece $X$ that lies between the side $2$ of $T$ and the side $3$ of $U$. The side $2$ of $T$ goes from $V$ to the corner $2$ of $T$ on $\partial\Delta$.
By (1.c) the other side of its wall has the length $s_2$ and starts at $V$ with the side $1$ or $2$ of $X$; so it is the side $2$, and it ends on $\partial\Delta$ with the angle $160$. Contradiction. $\square$

## 4. $n=2p$ (proof of Claims 5 and 6(b))

Let $p\ge5$ be a prime, $n=2p$. By Claims 2 and 4 the pieces are triangles or quadrilaterals.

**4.1 Triangles.** Laczkovich proved (*Tilings of convex polygons with congruent triangles*, Discrete Comput. Geom. 48 (2012), 330–372, Theorem 3.3): an equilateral triangle can be dissected into congruent triangles with the angles $\alpha,\beta,\gamma$ (for some number of pieces) if and only if, in some order, they are $30,30,120$, or $30,90,60$, or
$\gamma\in\{60,120\}$ and $\sin\alpha,\sin\beta,\sin\gamma$ are pairwise commensurable. In the last case $\alpha$ is $60$ or an irrational multiple of $180^\circ$: if $\alpha$ is a rational multiple, then $\cos2\alpha=1-2\sin^2\alpha=1-\frac32r^2$ with a rational number $r=\sin\alpha/\sin60^\circ$, and by Niven's theorem $\cos2\alpha\in\{0,\pm\frac12,\pm1\}$; this gives $r=1$.
So the angles are $60,60,60$; $30,30,120$; $30,60,90$; or $60,\beta,120-\beta$ or $120,\alpha,60-\alpha$ with irrational multiples $\beta$, resp. $\alpha$, of $180^\circ$.

In the first three cases take the sides $1,1,1$; $1,1,\sqrt3$; $1,\sqrt3,2$. Then $A(s)=1,1,2$, and $L=x+x'\sqrt3$ with integers $x,x'\ge0$. $L^2=nA(s)$ is rational, so $xx'=0$, and $n=x^2$; $n\in\{x^2,3x'^2\}$; $2n\in\{x^2,3x'^2\}$. None of $2p$, $4p$ is of the form $x^2$ or $3x'^2$.
In the last two cases the two irrational angles occur equally often at every vertex (see the formulas for $(x'-x)\beta$ and $(x'-x)\alpha$ in the proof of Proposition 5.2). So for every $n$ there are integers $N_1,N_{-1}$, sums of $n$ signs, with $N_1N_{-1}=3n$, resp. $-3n$ (proof of (5.1), and (T2)). Both are $\equiv n\pmod2$. If $n\equiv2\pmod4$, then $4\mid N_1N_{-1}=\pm3n$, which is
false. This proves Claim 6(b) for triangles and Claim 5 for triangles.

*Remark (without Laczkovich's theorem).* If the two free angles occur equally often at every vertex, the last argument applies to all angles. Otherwise the proof of Proposition 5.2 gives finitely many triangles, and Lemma 5.1, whose proof only needs that $p$ divides $n$ exactly once, leaves for $n=2p$ the angles $12,72,96$; $60,48,72$; $120,24,36$; $120,12,48$ ($n=10$); $120$ with $\frac{60}7$,
$\frac{120}7$ or $\frac{180}7$ ($n=14$); $120$ with $\frac{300}{11}$ ($n=22$). In these eight cases $\sqrt{nA(s)}$ is not a sum of at most $n$ side lengths (`code_A2/check_2p.py`, $40$ digits).

**4.2 Quadrilaterals: the list.** By Proposition 3.2, Lemmas 4.1, 4.2(b) and Claim 6(a) the following angles remain (cyclic order): 60,120,60,120; 60,60,120,120; $60,\theta,120,180-\theta$; $60,90,90,120$; $60,30,150,120$; $\{30,90,120,120\}$; $\{20,80,120,140\}$; $\{15,90,120,135\}$; $\{30,45,120,165\}$.

*The parallelogram* $60,120,60,120$ does not occur for any $n$ (6.1).

*$60,\theta,120,180-\theta$ with $\theta\notin\{30,60,80,90,100,120,150\}$.* By 6.2 $N_1N_{-1}=3n$ with $N_{\pm1}\equiv n\pmod2$, for every $n$. If $n\equiv2\pmod4$, this is impossible as in 4.1. This completes the proof of Claim 6(b).

**4.3 The trapezoid $60,60,120,120$.** By 6.1 the sides are $s_3+\lambda,\lambda,s_3,\lambda$, $L=N\lambda$ with $N\equiv n\equiv0\pmod2$, $0<N\le n$, and $N^2\lambda=n(2s_3+\lambda)$. If $p\mid N$, then $N=2p=n$, and the argument of 6.1(b) applies with $n$ instead of $p$ (it only needs $|N|=n>3$). Let $p\nmid N$ and scale so that $\lambda=2n$; then $s_3=N^2-n$, $L=2nN$. If a side $S$ of $\Delta$ contains $x$ bases (long or short)
and $x'$ is the number of long bases and legs, then $L=xs_3+x'\lambda$. So $2n=4p$ divides $x(N^2-2p)$. Since $N$ is even, $N^2-2p$ is twice an odd number, and it is not divisible by $p$. So $2p\mid x$. A piece has at most one side on $S$, so $x\in\{0,n\}$. As in 6.1(a) this gives a contradiction: one side $S$ has $x=n$, so every piece has a base on $S$; at the opposite corner a long base lies on another side $S'$, so
every piece has a base on $S'$; but the bases of a piece are parallel.

**4.4 $60,80,120,100$.** By 6.4, for every $n$: $N\equiv n\pmod2$, $N^2(\mathsf T-\mathsf q)=3n(\mathsf T+\mathsf q)$, $\mathsf T:\mathsf q=x:y$ with coprime integers, $x>|y|$, and the relation (1.2) of every wall is $\Delta_a=\Delta_d=yj$, $\Delta_b=-\Delta_c=-xj$ with an integer $j$. Let $N=2\nu$, $1\le\nu\le p$; so
$$2\nu^2(x-y)=3p(x+y). \tag{4.1}$$
If $\nu<p$, then $p\mid x-y$; if $\nu=p$, then $2p(x-y)=3(x+y)$ and $p\mid x+y$. In particular $y\ne0$ (for $y=0$, $x=1$ neither is possible) and $x+|y|\ge p$. If $j\ne0$ for some wall, then $2(x+|y|)|j|\le n=2p$ by (1.3), so $x+|y|=p$. In the first case $x-y=p$ and $x+y=p-2|y|$, and (4.1) gives $2\nu^2=3(p-2|y|)$; the right side is odd. In the second case $x+y=p$ and $2(x-y)=3$.
Both are impossible. So all relations are trivial, which contradicts Lemma 1.2.

**4.5 Angles that are multiples of $30$: preparation.** We use 2.3 of `constructor_A.md`: $P+R=a_1+ia_2$, $P-R=a_3+ia_4$, and (2.4). A piece with real $\kappa_T$ contributes $1$ or $-1$ to $a_1$ and to $a_3$ and nothing to $a_2,a_4$; a piece with imaginary $\kappa_T$ contributes $1$ or $-1$ to $a_2$ and to $a_4$ and nothing to $a_1,a_3$. So
$$a_1+a_2\equiv a_3+a_4\equiv n\equiv0\pmod2,\qquad|a_1|+|a_4|\le n=2p. \tag{4.2}$$
Suppose that $\ell_1,\ell_2$ are linearly independent over $\mathbb Q$ (*independent case*). Then $a_2=a_3=0$, so $a_1=2\alpha_1$, $a_4=2\alpha_4$ with $|\alpha_1|+|\alpha_4|\le p$. If $\alpha_1$ and $\alpha_4$ are both divisible by $p$, then $(\alpha_1,\alpha_4)=(\pm p,0)$ or $(0,\pm p)$ (not both are $0$, because $L>0$), and we have equality in (4.2). So
$$\begin{array}{l}\text{if }\alpha_1=\varepsilon p,\ \varepsilon=\pm1:\ \kappa_T=\varepsilon\text{ for all }T;\\ \text{if }\alpha_4=\varepsilon p:\ \kappa_T=\varepsilon i\text{ for all direct and }\kappa_T=-\varepsilon i\text{ for all reversed pieces.}\end{array} \tag{4.3}$$
The value of the side $j$ of $T$ is $\kappa_T\eta_j$ for direct and $\kappa_T\bar\eta_j$ for reversed $T$; so in the second case of (4.3) a side with $\eta_j=\pm1$ has a value $\pm i$, and a side with $\eta_j=\pm i$ has the value $\varepsilon i\eta_j=\mp\varepsilon$ for all pieces. Only sides with the value $1$ lie on $\partial\Delta$.
We count sides on $\partial\Delta$ as follows: *(4.4) a piece has at most one side on each side of $\Delta$; it does not have two parallel sides on $\partial\Delta$; if two sides of a piece with a common corner lie on two different sides of $\Delta$, then this corner fills a corner of $\Delta$ (the lines meet there), so its angle is $60$, and there are at most three such pieces.*

**4.6 $60,90,120,90$ and $60,30,120,150$ (or $60,150,120,30$).** Let $a,b,c,d$ be the sides with the ends $(60,\theta),(\theta,120),(120,180-\theta),(180-\theta,60)$, $\mathsf T=a+d$, $\mathsf q=b-c$, $3A(s)=\mathsf T^2-\mathsf q^2$, as in 6.2. We have $\eta=(1,-i,i,1)$, $\ell=\mathsf T-i\mathsf q$ for $\theta=90$ and $\eta=(1,i,-i,1)$, $\ell=\mathsf T+i\mathsf q$ for $\theta=30,150$.

*Dependent case, $\theta=90$.* By 6.3 $s=(\sqrt3x-y,x+\sqrt3y,x-\sqrt3y,\sqrt3x+y)$ with coprime integers $x>\sqrt3|y|$, and $\lambda^2=3n(x^2-y^2)=6p(x^2-y^2)$ with an integer $\lambda$. So $\lambda$ is even, $x^2-y^2$ is even, and since $x,y$ are coprime, both are odd. $y=0$ would give $\lambda^2=6p$, impossible for $p\ge5$. So $p\mid x^2-y^2\ne0$; as $x\pm y$ are even, $2p$ divides one of them, and
$x+|y|\ge2p=n$. The relation of a wall is given in 6.3 by integers $j_1,j_2$ with $\sum|\Delta_j|=\max(|yj_2|,|xj_1|)+\max(|xj_2|,|yj_1|)$, and here $j_1\equiv j_2\pmod2$. If $j_1,j_2$ are odd, the sum is $\ge2x>x+|y|\ge n$; if they are even and not both $0$, it is $\ge2x+2|y|>n$. Both contradict (1.3). So all relations are trivial, against Lemma 1.2.

*Dependent case, $\theta=30$ (or $150$, the mirror image).* By 6.3 $s=(\sqrt3x-y,x,x-\sqrt3y,y)$ with coprime positive integers, $x>\sqrt3y$, $\lambda^2=6p(x^2-y^2)$. As before $x+y\ge2p=n$. The argument of 6.3 with $n$ instead of $p$ gives: $j_1=0$ for every wall, and if $j_2\ne0$, then $x+y=n$, every piece has a side on the wall, and one side of the wall consists of exactly $x\ge2$ sides $d$, which is impossible. So all relations are trivial,
against Lemma 1.2.

*Independent case.* Let $a_4'=a_4$ for $\theta=90$ and $a_4'=-a_4$ for $\theta=30,150$. Then (2.4) says $a_1\mathsf T+a_4'\mathsf q=3L$. If we replace $Q$ by its mirror image, then $\theta$ and $180-\theta$, $a$ and $d$, $b$ and $c$, and the direct and the reversed pieces are exchanged. The number $\kappa_T$ is the value of the side $a$; it does not change, because $\eta_a=\eta_d=1$. So $P$ and $R$ are exchanged, $a_1$ stays the same, and $a_4$ and $\mathsf q$ change their signs. So we may assume $a_4'\ge0$, with $\theta\in\{90,30,150\}$. From $L^2=nA(s)$ we get
$$3n(\mathsf T^2-\mathsf q^2)=(a_1\mathsf T+a_4'\mathsf q)^2 . \tag{4.5}$$
Let $\rho=\mathsf q/\mathsf T$. It lies in $\mathbb Q(\sqrt3)$ by Lemma 1.3, it is irrational, and it is a zero of $(3n+a_4^2)\rho^2+2a_1a_4'\rho+a_1^2-3n$. So $\frac14$ of the discriminant, $3n(3n+a_4^2-a_1^2)$, is $3w^2$ with a rational number $w>0$; $w^2=2p(6p+a_4^2-a_1^2)$ is an integer, so $w=2pw'$ with an integer $w'$, and $a_4^2-a_1^2=2p(w'^2-3)$. The left side is divisible by $4$, so $w'$ is odd. Put
$v=\frac{w'^2-3}2$, $m=v+3$; $v$ is odd, $v\ge-1$, and $6v+9=3w'^2$. Now $\alpha_4^2-\alpha_1^2=pv\ne0$. So $p$ divides one of the positive numbers $|\alpha_4|+|\alpha_1|$, $\big||\alpha_4|-|\alpha_1|\big|$, and $|\alpha_4|+|\alpha_1|\le p$; hence $|\alpha_4|+|\alpha_1|=p$ and $|\alpha_4|-|\alpha_1|=v$, that is
$$|a_1|=p-v,\qquad a_4'=p+v,\qquad-1\le v\le p . \tag{4.6}$$
In particular $a_4'>0$, and there is equality in (4.2): $|a_1|$ pieces (*type I*; there are none if $a_1=0$) have $\kappa_T=\varepsilon_1:=\operatorname{sgn}a_1$, and the others (*type II*) have $\kappa_T=\operatorname{sgn}(a_4)\,i$ if they are direct, $-\operatorname{sgn}(a_4)\,i$ if they are reversed. The values are: type I: $\varepsilon_1$ for $a,d$ and $\pm i$ for $b,c$; type II: $\pm i$ for $a,d$, $1$ for $b$, $-1$ for $c$ (for $\theta=90$ we have
$\operatorname{sgn}a_4=1$, $\eta_b=-i$; for $\theta=30,150$ $\operatorname{sgn}a_4=-1$, $\eta_b=i$). So $\partial\Delta$ contains only sides $b$ of type II and, if $a_1>0$, sides $a,d$ of type I.

Suppose that $a_1\le0$. Then $\partial\Delta$ consists of sides $b$, with the ends $\theta$ and $120$. The first side on a side of $\Delta$ starts at a corner of $\Delta$ with an angle $\le60$, so $\theta=30$, and it ends with $120$; at a half vertex $120$ is followed by an angle $\le60$, so the next side starts with $30$ and ends with $120$, and so on; the last one ends with $120$ at a
corner of $\Delta$. Contradiction. So $a_1=p-v>0$, $v<p$.

Put $X=\mathsf T+\mathsf q$, $Y=\mathsf T-\mathsf q$; both are positive. (4.5) becomes $6pXY=(pX-vY)^2$, $3L=pX-vY$, so $(pX/Y)^2-2mpX/Y+v^2=0$ and $pX/Y=m\pm\sqrt{6v+9}=m\pm w'\sqrt3$. From $L>0$ we get $3\pm w'\sqrt3>0$, so the sign is $+$, or $w'=1$. In the latter case $v=-1$, and with the sign $-$ we would have $X/Y=\frac{2-\sqrt3}p<2-\sqrt3$. But $|\mathsf q|<\mathsf T/\sqrt3$ (for $\theta=90$ this follows from
$b,c>0$, since $b,c=\frac{\mathsf T}{2\sqrt3}\pm\frac{\mathsf q}2$; for $\theta=30$ from $c=\frac{\mathsf T}{\sqrt3}-\mathsf q>0$, $\mathsf q>0$, and for $\theta=150$ by symmetry), so $X/Y>\frac{\sqrt3-1}{\sqrt3+1}=2-\sqrt3$. So the sign is $+$. We scale such that
$$Y=p,\qquad X=m+w'\sqrt3,\qquad3L=p(X-v). \tag{4.7}$$
Let $\mathfrak p$ be a prime of $\mathbb Q(\sqrt3)$ over $p$. Modulo $\mathfrak p$ we have $Y\equiv0$, $L\equiv0$ and $\mathsf T\equiv\mathsf q\equiv\frac X2$, and $X$ is a unit, because its norm is $m^2-3w'^2=v^2$ and $v$ is odd with $|v|<p$. The sides are
$$\theta=90:\ a,d=\tfrac{\mathsf T}2\mp\tfrac{\mathsf q}{2\sqrt3},\ b=\tfrac{\mathsf T}{2\sqrt3}+\tfrac{\mathsf q}2;\qquad\theta=30:\ a=\mathsf T-\tfrac{\mathsf q}{\sqrt3},\ b=\tfrac{\mathsf T}{\sqrt3},\ d=\tfrac{\mathsf q}{\sqrt3};\qquad\theta=150:\ a=-\tfrac{\mathsf q}{\sqrt3},\ b=\tfrac{\mathsf T}{\sqrt3}+\mathsf q,\ d=\mathsf T+\tfrac{\mathsf q}{\sqrt3}.$$
So modulo $\mathfrak p$ in all cases $b\equiv d\not\equiv0$ and $a\equiv\varrho\,b$ with $\varrho=2-\sqrt3$, $\sqrt3-1$, $\frac{1-\sqrt3}2$. If a side $S$ of $\Delta$ contains $x_a,x_b,x_d$ sides $a,b,d$, then $L=x_aa+x_bb+x_dd$ gives $x_a\varrho+x_b+x_d\equiv0$ modulo every $\mathfrak p$ over $p$. The coefficient of $\sqrt3$ in $\varrho$ is not divisible by $p$; so $p\mid x_a$, and then $p\mid x_b+x_d$. So every side of $\Delta$ contains
at least $p$ sides of pieces. By (4.4) $\partial\Delta$ contains at most $n+3=2p+3$ sides of pieces: a piece of type II has at most one side there (a side $b$), and a piece of type I has two only if its angle $60$ fills a corner of $\Delta$. So $3p\le2p+3$, a contradiction.

**4.7 The trapezoid $60,90,90,120$.** By 6.3 $s=(x+\frac l2,\frac{\sqrt3}2l,x,l)$, $\ell=\frac32l-i\frac{\sqrt3}2l$: the independent case. $\eta=(1,-i,-1,1)$, $A(s)=(2x+\frac l2)l$. Let $l=2$. By (2.4) $L=a_1+a_4/\sqrt3$, and $L^2=n(4x+2)$ gives $x=X_0+X_1\sqrt3$ with
$$X_0=\frac{3\alpha_1^2+\alpha_4^2}{6p}-\frac12,\qquad X_1=\frac{\alpha_1\alpha_4}{3p}.$$
Let a side $S$ of $\Delta$ contain $x_j$ sides $j$, and let $B=x_1+x_3$ be the number of bases. The two parts of $L=\sum x_js_j$ are
$$BX_0+x_1+2x_4=2\alpha_1,\qquad BX_1+x_2=\tfrac23\alpha_4 .$$
The corner type is $\{60\}$, the half types are $\{60^3\},\{60,120\},\{90,90\}$; so on $S$ there are at least two more ends $60$ than ends $120$, and $x_1-x_3\ge2$. So $B\ge2$. Unless $p$ divides both $\alpha_1$ and $\alpha_4$, we have $p\mid B$: by the second equation if $p\nmid\alpha_1\alpha_4$, and by the first one if $p$ divides exactly one of them. So $B\ge p$ for each of the three sides, but by (4.4) there are at most $n=2p$ bases on
$\partial\Delta$. Contradiction. So we have (4.3).

*$\alpha_4=\varepsilon p$.* The sides $1$ and $4$ have values $\pm i$; but at the corners of $\Delta$ both sides at an angle $60$ lie on $\partial\Delta$. Contradiction.

*$\alpha_1=p$* ($\alpha_1>0$ because $L>0$). All $\kappa_T=1$, the sides $1,4$ have the value $1$, the sides $3$ have $-1$, the sides $2$ have $-i$ (direct) or $i$ (reversed). So the sides $2$ do not lie on $\partial\Delta$, and a wall that contains a side $2$ contains only sides $2$, on both sides. At an interior vertex of a wall exactly one side of the wall is flat; since all sides $2$ have the same length, such a wall has exactly one side $2$ on
each side. So the pieces are matched in pairs with a common side $2$; their values are opposite, so one is direct and the other one is reversed, and they are mirror images in the line of the common side. As the angles at the side $2$ are $90$, the union of such a pair is a trapezoid with the angles $60,60,120,120$. So $\Delta$ is dissected into $p$ congruent convex trapezoids, which contradicts Claim 1.

**4.8 The trapezoid $60,30,150,120$.** By 6.3 $s=(x+2l,\sqrt3l,x,l)$, $\ell=3l+i\sqrt3l$: the independent case. $\eta=(1,i,-1,1)$, $A(s)=2(x+l)l$. Let $l=1$. By (2.4) $L=a_1-a_4/\sqrt3$, and $L^2=2n(x+1)$ gives $x=X_0+X_1\sqrt3$ with $X_0=\frac{3\alpha_1^2+\alpha_4^2}{3p}-1$, $X_1=-\frac{2\alpha_1\alpha_4}{3p}$. With $B=x_1+x_3$
$$BX_0+2x_1+x_4=2\alpha_1,\qquad BX_1+x_2=-\tfrac23\alpha_4 .$$
$B\ge1$ for every side $S$: otherwise $S$ consists of sides $2$ (ends $30,150$) and $4$ (ends $120,60$); the first side starts with $60$ or $30$ and ends with $120$ or $150$; after such an end the next side starts with $60$ or $30$, since the sum at a half vertex is $180$; so the last side ends with $120$ or $150$, a contradiction. As in 4.7: unless $p$ divides both $\alpha_1$ and $\alpha_4$, we have $p\mid B$ and $B\ge p$ for each side, against (4.4). So we have (4.3).

*$\alpha_4=\varepsilon p$.* Then $\varepsilon=-1$, $X_1=0$ and $x_2=\frac23p$, which is not an integer.

*$\alpha_1=p$.* All $\kappa_T=1$; $x=X_0=p-1$, $s=(p+1,\sqrt3,p-1,1)$. The sides $1,4$ have the value $1$, the sides $3$ have $-1$, the sides $2$ have $\pm i$. The sides $3$ do not lie on $\partial\Delta$. If a wall contains a side $3$, then one side of it consists of sides with the value $-1$, that is, of sides $3$ only; there is only one of them, since two of them would have a half vertex with two angles from $\{150,120\}$ between them. So the wall
has the length $p-1$, and its other side consists of sides $1$ and $4$, hence of $p-1$ sides $4$. There are $2p$ sides $3$ on $2p$ different walls, and we would need $2p(p-1)$ sides $4$. Contradiction.

**4.9 $\{30,90,120,120\}$.** For the two cyclic orders (closing equations as in 7.1)

| | $30,90,120,120$ | $30,120,90,120$ |
|---|---|---|
| $s$ | $(\sqrt3z,\ x,\ z-x,\ z+x)$ | $(x+\sqrt3y,\ x,\ y,\ y+\sqrt3x)$ |
| $\eta$; $\ell$ | $(1,-i,i,-i)$; $\sqrt3z-3ix$ | $(1,-1,i,-i)$; $\sqrt3(y-ix)$ |
| $A(s)$; $L$ | $z^2+2xz-x^2$; $a_4x+\frac{a_1}{\sqrt3}z$ | $x^2+y^2+2\sqrt3xy$; $\frac1{\sqrt3}(a_1y+a_4x)$ |
| $L^2=nA(s)$ | $(a_4^2+n)x^2+2(\frac{a_1a_4}{\sqrt3}-n)xz+(\frac{a_1^2}3-n)z^2=0$ | $(3n-a_4^2)x^2+2(3\sqrt3n-a_1a_4)xy+(3n-a_1^2)y^2=0$ |
| $\frac14$ discriminant | $n\big(2n+a_4^2-\frac{a_1^2}3-\frac2{\sqrt3}a_1a_4\big)$ | $3n\big(6n+a_1^2+a_4^2-2\sqrt3a_1a_4\big)$ |

In the dependent case, after the scaling of 7.1, $L^2$ is rational and $A(s)$ is irrational (this does not depend on $n$). In the independent case the ratio of the two parameters lies in $K=\mathbb Q(\sqrt3)$, so the discriminant is a square in $K$. Let $\mathfrak p\mid p$. Since $n=2p$ has the valuation $1$, the second factor is $0$ or has an odd valuation, so it is $\equiv0$ modulo every $\mathfrak p\mid p$, and $p$ divides its rational part and its coefficient of $\sqrt3$. In both cases this gives
$p\mid a_1a_4$ and $p\mid 3a_4^2-a_1^2$, resp. $p\mid a_1^2+a_4^2$; so $p$ divides $\alpha_1$ and $\alpha_4$, and we have (4.3).

*Order $30,90,120,120$.* If $\alpha_1=\varepsilon p$, $\alpha_4=0$, then $\frac14$ of the discriminant is $2p(4p-\frac43p^2)<0$, impossible. If $\alpha_4=\varepsilon p$, then $L=a_4x>0$ gives $\varepsilon=1$; the values of the sides $1,2,3,4$ are $\pm i,1,-1,1$. So $\partial\Delta$ consists of sides $2$ (ends $90,120$) and $4$ (ends $120,30$). The corner type is $\{30,30\}$, so the first side on a side of $\Delta$ starts with $30$; it is a side $4$ and ends with
$120$. The only half type with $120$ is $\{120,30,30\}$; so the next side starts with $30$, and it is again a side $4$ that ends with $120$; and so on. So the last side ends with $120$ at a corner of $\Delta$. Contradiction.

*Order $30,120,90,120$.* If $\alpha_1=\varepsilon p$, then $\varepsilon=1$, all $\kappa_T=1$, and only the sides $1$ (ends $30,120$) have the value $1$. If $\alpha_4=\varepsilon p$, then $\varepsilon=1$, the values of the sides $1,2,3,4$ are $\pm i,\mp i,-1,1$, and only the sides $4$ (ends $120,30$) lie on $\partial\Delta$. In both cases we get the same contradiction: every side on $\partial\Delta$ starts with $30$ and ends with $120$.

**4.10 $\{20,80,120,140\}$.** Lemma 7.1 holds for $n=2p$, since its proof only uses that $p$ divides $n$ exactly once. As in 7.2, $p\mid N$. Since $N\equiv n\pmod2$ and $0<|N|\le2p$, $|N|=n$, and Lemma 2.2(ii) at a corner $\{20,20,20\}$ of $\Delta$ gives $3\mu=2$. Contradiction.

**4.11 $\{15,90,120,135\}$ and $\{30,45,120,165\}$.** Lemma 7.2 holds for $n=2p$ for the same reason: $P\equiv R\equiv0\pmod p$ in $\mathbb Z[\zeta_8]$. In the notation of 7.3 $\sum|P_j|+\sum|R_j|\le2p$; all these integers are divisible by $p$, not all are $0$, and their sum is $\equiv n\equiv0\pmod2$. So either one of them is $\pm2p$ or two of them are $\pm p$, and in both cases every piece contributes with the right sign. Let the *type* of a piece be its orientation ($D$
for direct, $D'$ for reversed) together with $\kappa_T$. So there are at most two types, and if there are two, each occurs $p$ times.

*Types at a corner of $\Delta$.* Let the corner be filled by $r$ pieces with the same angle $\alpha=\frac{60}r$, let $T_1,\dots,T_r$ be their counterclockwise order, starting from the side of $\Delta$ that leaves the corner in the counterclockwise direction (direction $1$), and let $j$ be the number of the corner of $Q$ with the angle $\alpha$. The piece $T_{m+1}$ leaves the corner on the ray with the direction $e^{im\alpha}$, on its side $j$ if it is direct and on
its side $j-1$ if it is reversed. So $\kappa_{T_{m+1}}=\chi(e^{i\alpha})^m\bar\eta_j$ for direct and $\kappa_{T_{m+1}}=\chi(e^{i\alpha})^m\eta_{j-1}$ for reversed pieces. These numbers $\chi(e^{i\alpha})^m$, $0\le m<r$, are $1,\zeta_8,\zeta_8^2,\zeta_8^3$ for $\alpha=15$, $r=4$, and $1,i$ for $\alpha=30$, $r=2$. They are different, so the $r$ pieces have $r$ different types. (All three corners of $\Delta$ can be treated in this way, because $\chi(\omega)=1$.)

*$\{15,90,120,135\}$.* Here $r=4$, but there are at most two types. Contradiction.

*$\{30,45,120,165\}$.* Here $r=2$, $\chi(e^{i30^\circ})=i$. Let the angle $30$ be the corner $1$. Then $\eta_1=1$, $\eta_4=-c_1=-i$, so $T_1$ has the type $(D,1)$ or $(D',-i)$, and $T_2$ has the type $(D,i)$ or $(D',1)$. So there are two types, and both occur at every corner of $\Delta$. The side of $T_1$ on $\partial\Delta$ is the side $1$ or $4$, respectively, and that of $T_2$ is the side $4$ or $1$, respectively. The angle $165$ is not low. Let
$\zeta=\zeta_8$; $c=i,\zeta^3,1,\zeta^3$ for the angles $30,45,120,165$.

*Order $30,45,120,165$:* $\eta=(1,\zeta,-\zeta,-i)$. The side $4$ has the end $165$, so it does not lie on $\partial\Delta$. So the types are $(D,1)$ and $(D',1)$, and all $\kappa_T=1$. All sides $1$ have the value $1$, and no side has the value $-1$. So all $n$ sides $1$ lie on $\partial\Delta$, and $\partial\Delta$ contains no other sides. Hence each side of $\Delta$ consists of $\frac n3$ sides $1$; but $3\nmid2p$. Contradiction.

*Order $30,45,165,120$:* $\eta=(1,\zeta,i,-i)$. If the types are $(D,1),(D',1)$, all $\kappa_T=1$, no side has the value $-1$, and we get the same contradiction. If they are $(D,1),(D,i)$, the values that occur are $1,\zeta,i,-i$ and $i,\zeta^3,-1,1$; the side $2$ of a piece of the type $(D,1)$ has the value $\zeta$, it does not lie on $\partial\Delta$, and no side has the value $-\zeta$; contradiction. If they are $(D',-i),(D',1)$, the values are
$-i,\zeta^{-3},-1,1$ and $1,\zeta^{-1},-i,i$, and the value $\zeta^{-1}$ has no partner $-\zeta^{-1}=\zeta^3$; contradiction. If they are $(D',-i),(D,i)$, the values are $-i,\zeta^{-3},-1,1$ and $i,\zeta^3,-1,1$, so $\partial\Delta$ consists of sides $4$ (ends $120,30$). The half types with $120$ are only $\{120,30,30\}$; so, as in 4.9, every side on a side of $\Delta$ starts with $30$ and ends with $120$. Contradiction.

*Order $30,120,45,165$:* $\eta=(1,-1,-\zeta,-i)$. The side $4$ has the end $165$; so the types are $(D,1),(D',1)$, all $\kappa_T=1$, and only the sides $1$ (ends $30,120$) lie on $\partial\Delta$. Contradiction as before.

This proves Claim 5. $\square$

*Corollary.* $1$ is trivial; $4,9,16$: equilateral triangles; $2,8,18$ and $6$: halves and sixths of equilateral triangles (right triangles), $3$ and $12$: triangles with the angles $30,30,120$. The impossible values are the primes $5,7,11,13,17,19$ and $10=2\cdot5$, $14=2\cdot7$. $\square$

## 5. Controls (not used in the proofs)

* `code_A2/corner_test.py` fills the neighbourhood of a corner of a large equilateral triangle by a backtracking search with copies of a given pentagon (floating point). It was run for 764 pentagons of the cases (P1)–(P4), random ones and ones with coincidences between the sides (for example $s_3=s_5$ in (P1) and $s_4=s_5$ in (P2)). In all cases the search ends after at most $6$ pieces. A second program, written by an internal referee, treats all side lengths at once (it splits the set of side vectors whenever a comparison is undetermined) and gives the same result with at most $7$ pieces. (For the equilateral triangle, the kite
  and the trapezoid $1,1,1,2$ it does not end.)
* `search.cpp` of the first part and an independent program (`code_A2/pent_fixed.cpp`, `pent_fixed.py`, with the prescribed angles of (P1) with $y=150$, (P2), (P3), (P4)) were applied to all marked dual graphs for pentagons with $9\le n\le14$ ($1,4,36,215,1193,6516$ graphs, made with the generator plantri of Brinkmann and McKay). There is no dissection. For $n=14$ the first program finds $61$ labellings with possible angles, none with
  possible sides; the second one $31$, none with possible sides.
* `code_A2/check_2p.py` checks the closing equations, the forms $\ell$ and $A(s)$ and the discriminants of Section 4 symbolically.
* An internal referee checked the number theory of Section 4 by exact enumeration of all $(\alpha_1,\alpha_4)$ for $p\le31$, and searched for dissections with $n=10,14$ (and, for the orders left by Lemma 4.1, $n=22,26$) for all special quadrilaterals (floating point); there are none, while the program finds the known ones for $n=3,6,12$.

## 6. What it says about the problem on the sheet; what stays open

For convex pieces the six undecided values $n\le20$ are settled negatively. The question itself allows non-convex and disconnected pieces, and there $7\in S$ remains open. For convex pieces composite numbers with other prime factorizations remain open; the first ones are $15$ and $20$. For them the generic quadrilaterals $60,\theta,120,180-\theta$ satisfy $N_1N_{-1}=3n$ with admissible factors, for example $45=5\cdot9$.

## 7. Literature

As in Section 11 of `constructor_A.md`; in addition Theorem 3.3 of Laczkovich (2012), quoted in 4.1 (read in the original; Beeson, arXiv:1812.07014v4, states it in the second form). Claim 4: NEW AS FAR AS WE CAN TELL. (For rectangles instead of triangles Rao, Ren and Wang announce the analogous statement, for every number of pentagons, with the help of a computer, arXiv:2001.03289, reference [9] there, "in preparation".) Claim 5: NEW AS FAR AS WE CAN TELL for quadrilaterals; for triangles we did not find it
stated, but it follows easily from the methods of Beeson and Laczkovich. Claim 6: NEW AS FAR AS WE CAN TELL.

## 8. Steps to attack

0. Two internal hostile readings (Sections 1–3, and Section 4) found no error; their small additions are included. The following steps are the ones to attack.
1. Section 2: every use of (1.b) and (1.c); the inequalities between the sides; completeness of the types of vertices with $c,d,e$ in 2.4.
2. 4.6: the assumption $a_4'\ge0$ (mirror image), the equality case of (4.2), the values of the two types, the reduction modulo $\mathfrak p$, and the count (4.4).
3. 4.9: the odd valuation of the second factor.
4. 4.11: the types at the corners; that Lemma 7.2 needs only that $p$ divides $n$ exactly once.
5. 4.1: the quotation of Laczkovich's theorem.

## 9. Proposed text for the sheet (LaTeX; it replaces the text of Section 13 of the first part)

```latex
\begin{theorem*}[congruent convex pieces]
(a) An equilateral triangle cannot be divided into congruent convex polygons with five or more sides.
(b) Let $p\ge5$ be a prime number. An equilateral triangle cannot be divided into $p$ or into $2p$ congruent convex polygons.
Reflected copies are allowed, and the pieces need not meet edge to edge.
\end{theorem*}
\noindent So $7,11,13,14,17,19$, the undecided numbers up to $20$, are impossible with convex pieces. For triangular pieces and prime numbers this is
Beeson's theorem \cite{Bee2}; for $5$ pieces it was obtained by Z.~He \cite{He5}. For the original question, where the pieces may be non-convex or
disconnected, the numbers remain undecided.

\smallskip
\noindent\emph{Idea of the proof.} A count of the angles shows that the pieces have at most five sides and leaves a short list of possible angles, for every number of
pieces. For pentagons the pieces near a corner of the triangle are forced and lead to a contradiction after at most five steps. For quadrilaterals let $\chi$ be a
homomorphism from the group of directions to the roots of unity with $\chi(-1)=-1$ and $\chi(e^{2\pi i/3})=1$. If we add $\chi$(direction)$\cdot$length over the
boundaries of all pieces, everything inside cancels, and the sides of the triangle give $3L$. For the angles $60,\theta,120,180-\theta$, except for a few values of $\theta$,
a variant of this argument gives two integers $N_1,N_{-1}$, sums of $n$ signs, with $N_1N_{-1}=3n$. If $n$ is a prime $p\ge5$, one of them is $p$, so all signs are equal, and all vertex figures are determined, which
contradicts the shape of the pieces; if $n=2p$, both are even, a contradiction modulo $4$. For the finitely many special angles the side lengths lie in a fixed
number field; the equation $L^2=n\cdot\mathrm{area}$ is reduced modulo $p$ and shows that a side of the triangle or a segment inside would have to contain too
many sides of pieces, or that the shape of the pieces could be varied, which is impossible by the equality case of Minkowski's inequality for mixed areas.
```

## Errata after the audit (22 December 2026, 11:46 PT; added by the recorder, the text above is unchanged)

Audited version: md5 41e6600818e8206ccfb0e282da92a7ce. No statement and no step of a proof changes; all points are credits or wording. Source: `audit_hostile_A2.md`, Section 5 (R1–R3, O1, O2).

- **E1 (4.1 and Section 7; R1).** For triangular pieces the case n = 2p follows at once from Laczkovich's list and from Beeson, arXiv:1812.07014v4, Corollary 1 (based on a theorem of J. P. Harries): if the angles are not rational multiples of 180°, then n = m²ab with the sides a, b at the angle 60 or 120, coprime integers ≥ 2. For n = 2p this gives {a,b} = {2,p} and c² = (p∓1)²+3, which is not a square for p ≥ 5. Claim 6(b) for triangles follows in the same way, because 8 divides ab if ab is even. So for triangles Claims 5 and 6(b) are known in substance.
- **E2 (Section 7; R2).** P. Majer asked on 3 May 2025 (comment at MathOverflow 491729) whether a triangle can be dissected into congruent m-gons with m > 4; according to the reply, for convex pieces neither an example nor a proof of impossibility was known. Claim 4 answers this for the equilateral triangle. For k ≥ 6 a triangle is not a union of convex k-gons, congruent or not: B. Bernheim, Th. Motzkin, Comment. Math. Helv. 22 (1949), 93–102, Theorem 5, with credit to P. Mahlo (1908). It is a union of nine, but not of fewer, convex pentagons (Mathematics Stack Exchange 5083351, 2025). So only the case k = 5 of Claim 4 is new.
- **E3 (Section 9; R3).** The proposed text is replaced by the one on the sheet N230, which also contains the corrections of the first part.
- **E4.** The credit to Laczkovich for the additive function (E5 in the errata of `constructor_A.md`) applies here as well.
- **E5 (optional; O1, O2).** 4.11: in the orders 30,45,165,120 and 30,120,45,165 with all κ_T = 1 the values ζ, resp. −ζ, have no partner; this excludes them faster. 2.4: a full vertex with only one of the corners d, e is impossible because 225 and 195 are not multiples of 30.

Curated by Paata Ivanisvili

# Blind reconstruction of Statements 4, 5 and 6 (N230, second part)

Start 09:21 PT, 22 December 2026. Statements file: `blind_statements_A2.md`, md5 b7e0f075dc35d64795306d5578ae8ed0. Facts used: Statements 1 and 2 of `blind_statements_A.md`, the sheet N230.

**Version 1 (10:25 PT), level 1.** After 60 minutes without a complete proof of any of the three statements, the hints file (level 2) is opened after this version.

## Verdict table (version 1)

| statement | verdict | what is proved so far |
|---|---|---|
| 4 (pentagons) | NOT RECONSTRUCTED | impossible for the angles 60, 90, 105, 135, 150; for the angles 60, 120, x, y, z only the cases of Proposition 2 below are left; the angles 30, 90, 120, 135, 165 are open |
| 5 (2p pieces) | NOT RECONSTRUCTED | nothing beyond the reduction to Statements 1, 2, 4, 6 and further cases |
| 6(a) | **VALID** (level 2, hint H11) | complete proof in Section 4b |
| 6(b) | **VALID** (level 2, hint H13) | complete proof in Section 5 |

## 1. Vertices

Let Δ = T_1 ∪ … ∪ T_n be a dissection into congruent convex polygons. A point is a *vertex* if it is a corner of at least one piece.

**Lemma 1.** (a) At a corner of Δ, all pieces that contain it have a corner there, and their angles sum to 60°. (b) At a vertex in the interior of a side of Δ, all pieces that contain it have a corner there, and their angles sum to 180°. (c) At a vertex in the interior of Δ, either all pieces that contain it have a corner there, with angle sum 360°, or exactly one piece contains it in the interior of a side, and the corners of the other pieces there sum to 180°. (d) A segment on a side of Δ between two neighbouring vertices is a whole side of one piece.

*Proof.* (a) A corner of Δ is an extreme point of Δ, hence of every piece that contains it. (b) A piece that contains a point of a side of Δ in the interior of one of its sides has this side on the side of Δ, and near the point it fills the whole half-disc; then no other piece contains the point, and the point is not a vertex. (c) If a piece contains the point in the interior of a side, it fills a half-disc; two such pieces fill the whole disc, and then no piece has a corner there. (d) The interior of the segment contains no vertex, so it lies in one side of one piece. If this side were longer, then an endpoint of the segment would be an interior point of this side, which by (b) is impossible at a vertex. ∎

## 2. Corner lemma

Let M be the multiset of the angles of a piece. We say that an angle a ∈ M is *placeable* if there are angles a_1 = a, a_2, …, a_m ∈ M (repetitions allowed) with a_1 + … + a_m = 180.

**Lemma 2.** Suppose that the only way to write 60 as a sum of angles from M (repetitions allowed) is the single summand 60. Then at every corner A_0 of Δ there is exactly one piece P, it has a corner with the angle 60 at A_0, and its two sides at A_0 lie on the two sides of Δ. Each of the two corners of P that are neighbours of this corner has an angle that is placeable, or it is a corner of angle 60 of P that lies at another corner of Δ.

*Proof.* The angles at A_0 sum to 60, so there is one corner, with angle 60, and it fills the angle of Δ. Its sides at A_0 lie on ∂Δ. By Lemma 1(d) the other end of such a side is a vertex v on ∂Δ. If v is a corner of Δ, then the piece there is P with angle 60. Otherwise Lemma 1(b) shows that the angle of P at v is placeable. ∎

## 3. Statement 4, partial results

**Proposition 1.** There is no dissection into congruent convex pentagons with the angles 60, 90, 105, 135, 150.

*Proof.* The only sum equal to 60 is 60. A sum equal to 180 cannot contain 105, 135 or 150, because 75, 45 and 30 are not sums of the given angles. So only 60 and 90 are placeable. The piece has one angle 60 and one angle 90. By Lemma 2 both neighbours of the corner with angle 60 would have the angle 90, a contradiction. ∎

**Proposition 2.** Let the angles of a pentagon be 60, 120, x, y, z with x ≥ y ≥ z and x + y + z = 360. If there is a dissection, then y = 120, or z ∈ {36, 40, 45, 60, 90}, or z = 60/m for an integer m ≥ 2.

*Proof.* All angles are less than 180, so any two of x, y, z have a sum larger than 180. Hence y > 90 and x > 90. If z ≤ 30 and 60/z is an integer, we are in the last case. Otherwise the only sum of angles equal to 60 is a single angle 60, and Lemma 2 applies. If a sum equal to 180 contains x, then it contains no z, because x + z > 180, and it contains no y. So 180 − x is a sum of 60's and 120's, and since 180 − x < 90, we get x = 120. In the same way y is placeable only if y = 120. If a sum equal to 180 contains z, then it contains neither x nor y, so (j + 1)z = 180 − 60i − 120l for integers i, j, l ≥ 0, and (j + 1)z ∈ {60, 120, 180}. With z > 30 or 60/z not an integer, and z ≤ 120, this gives z ∈ {36, 40, 45, 60, 90, 120}. If none of these holds, only 60 and 120 are placeable, and the corner of P at A_0 with the angle 60 has two neighbours with the angle 120, although P has only one such angle. This is a contradiction. So y = 120 (this includes z = 120, because then x = y = z = 120) or z ∈ {36, 40, 45, 60, 90}. ∎

*Open for Statement 4:* the angles 30, 90, 120, 135, 165 (here every corner of Δ is filled by two angles 30), and the families of Proposition 2, for example the angles 60, 120, 120, 120, 120 (an equilateral triangle with two corners cut off).

## 4. Statement 6(a), partial results

**Proposition 3.** If there is a dissection into congruent quadrilaterals with the angles 40, 60, 100, 160, then the cyclic order is 60, 40, 160, 100. If there is one with the angles 60, 60, 90, 150, then the cyclic order is 60, 60, 150, 90, and at every corner of Δ lies the corner with angle 60 that is adjacent to the angle 90.

*Proof.* In both cases the only sum equal to 60 is 60. For 40, 60, 100, 160 the sums equal to 180 are 60+60+60, 100+40+40 and 40+40+40+60; so 160 is not placeable. By Lemma 2 the neighbours of the corner with angle 60 at a corner of Δ have the angles 40 and 100, because the piece has only one angle 60. For 60, 60, 90, 150 the sums equal to 180 are 60+60+60 and 90+90, so 150 is not placeable. So the corner at A_0 has the neighbours 60 and 90, and the order is 60, 60, 150, 90. If the other angle 60 of this piece were at a corner of Δ, it would also have the neighbours 60 and 90, but it has the neighbours 60 and 150. ∎

## 4b. Statement 6(a): proof

Level 2: the tool in Lemma 5 is hint H11. The rest is mine. Call an angle of the prototile *high* if it occurs in no sum of angles of $M$ equal to $180$ (repetitions allowed). A corner with a high angle lies at a corner of $\Delta$ or at a vertex with angle sum $360$.

**Lemma 5.** Let a side of a piece $T$ and a side of a piece $T'$ start at the same vertex $v$ in the same direction. If the side of $T$ is shorter, then the angle of $T$ at its other end is not high (and that end is not a corner of $\Delta$).
*Proof.* The other end lies in the interior of the side of $T'$, so by Lemma 1(c) the corners there sum to $180$. ∎

**(1) Angles $40,60,100,160$.** By Proposition 3 the order is $A=60,B=40,C=160,D=100$; $160$ is high. Let $a,b,c,d$ be the lengths of $AB,BC,CD,DA$. The directions of the sides are $0,140,160,240$ degrees, so $d\sin60=b\sin40+c\sin20$ and $a=\frac d2+b\cos40+c\cos20$. Hence $a-c\ge\frac{c\sin20}{2\sin60}-c(1-\cos20)+b\cos40>0$ and $a-b\ge\frac{b\sin40}{2\sin60}-b(1-\cos40)+c\cos20>0$ (numerically $0.197>0.061$ and $0.371>0.234$).
Let $P$ be the piece at a corner $A_0$ of $\Delta$. Its corner $D$ lies on a side of $\Delta$ (Lemma 2). There the remaining $80$ degrees are two angles $40$, of pieces $R$ (next to $P$, on the ray $DC$) and $S$ (with a side on $\partial\Delta$). The corner with angle $40$ has the sides $a$ (to $60$) and $b$ (to $160$). The side of $S$ on $\partial\Delta$ is not $b$, because $160$ is high and not $60$; so it is $a$, and $S$ has the side $b$ on the ray $\rho$ between $R$ and $S$. By Lemma 5 the side of $R$ on $\rho$ is at most $b$, and the side of $R$ on $DC$ is at most $c$. The two sides of $R$ are $a$ and $b$; so $a\le b$ or $a\le c$, a contradiction. ∎

**(2) Angles $60,60,90,150$.** By Proposition 3 the order is $A=60,B=60,C=150,D=90$, and $A$ lies at every corner of $\Delta$; $150$ is high. The directions of $AB=a,BC=b,CD=c,DA=d$ are $0,120,150,240$, so $d=b+\frac c{\sqrt3}$ and $a=b+\frac{2c}{\sqrt3}$. So $b<d<a$. Let $P$ be at the corner $A_0$. The other angle at $D$ (on $\partial\Delta$) is one angle $90$ of a piece $S$. Its corner with angle $90$ has the sides $c$ (to $150$) and $d$; the side on $\partial\Delta$ cannot be $c$, since $150$ is high. So $S$ has the side $c$ on the ray $DC$, and the corner $C$ of $S$ coincides with the corner $C$ of $P$. At this point the remaining angle is $60$. At $B$ (on $\partial\Delta$; it is not a corner of $\Delta$ by Proposition 3) there are two more angles $60$. Let $U$ be the piece next to $P$ on the ray $BC$. By Lemma 5 its side on $BC$ is at most $b$, because $C$ is high. The corners with angle $60$ have the sides $a,b$ or $a,d$. So this side is $b$, it ends at the corner $C$ of $U$, and this corner coincides with $C$ of $P$. But there only $60$ degrees are left, a contradiction. ∎

**(3) Angles $60,150,30,120$ in this cyclic order.** Let $AB=a,BC=b,CD=c,DA=d$ with $A=60,B=150,C=30,D=120$. The directions are $0,30,180,240$; so $b=\sqrt3\,d$ and $a=c-d$. All directions of sides in the dissection are multiples of $30$ degrees from the direction of a side of $\Delta$. Let $\chi$ be a homomorphism from the multiples of $30$ degrees (mod $360$) to $\mathbb C^*$ with $\chi(30^\circ)=i$; so $\chi(60^\circ)=-1$, $\chi(180^\circ)=-1$ and $\chi(120^\circ)=1$. As in Lemma 4, $\sum_jF(T_j)=F(\Delta)=3L$ for $F(P)=\sum(\text{length})\chi(\text{direction})$. A direct copy has $F=\chi(\cdot)(a+ib-c+d)=\pm b$ or $\pm ib$, because $a-c+d=0$; a reflected copy (directions $0,60,210,240$ of $AD,DC,CB,BA$) has $F=\chi(\cdot)(d-c-ib+a)$, again $\pm b$ or $\pm ib$. Taking real parts, $3L=bU$ with an integer $U$, so $L=\frac{U}{\sqrt3}d$.
The area of the piece is $\frac{\sqrt3}4d(2c-d)$, so $n(2\frac cd-1)=\frac{U^2}3$, and $\frac cd$ is rational. Each side of $\Delta$ is a sum of sides of pieces: $L=\alpha a+\beta b+\gamma c+\delta d$ with integers $\ge0$. Dividing by $d$ gives $\frac U{\sqrt3}=\beta\sqrt3+(\alpha(\tfrac cd-1)+\gamma\tfrac cd+\delta)$. The bracket is rational and $\ge0$, so it is $0$, and $\alpha=\gamma=\delta=0$. So every side of $\Delta$ consists of sides $b$ only. Such a side has the ends $B=150$ and $C=30$. A corner of $\Delta$ is filled by angles whose sides on $\partial\Delta$ are sides $b$; since $150>60$ and since the corner $A$ (angle $60$) has the sides $a$ and $d$, the first side on $A_0B_0$ starts at $A_0$ with $C$. If a side $b$ ends at an interior point of $A_0B_0$ with $B=150$, the remaining $30$ degrees are one angle $C$, so the next side starts with $C$ and ends with $B$. By induction every side $b$ on $A_0B_0$ ends with $B$, in particular the last one at the corner $B_0$ of $\Delta$; but $150>60$, a contradiction. ∎

## 5. Statement 6(b): proof

Level 2: hint H13 gave the form of the identity $N_1N_{-1}=3n$; the derivation below is mine.

**Formal directions.** Let the piece be one of
(Q) a quadrilateral with angles $60,\theta,120,180-\theta$ in this cyclic order;
(T1) a triangle with angles $60,\beta,120-\beta$; (T2) a triangle with angles $120,\alpha,60-\alpha$.
Write $\tau$ for $\theta$, $\beta$ or $\alpha$. In all three cases every angle is an integer combination $k\cdot60+m\tau$ (e.g. $180-\theta=3\cdot60-\theta$). Call a vertex *balanced* if $\tau$ and its partner ($180-\theta$, $120-\beta$ or $60-\alpha$) occur there equally often.

**Lemma 3.** If all vertices are balanced, then every side of every piece (traversed counterclockwise) can be given a formal direction $(k,m)\in\mathbb Z/6\times\mathbb Z$ such that the real direction is $60k+m\tau$ degrees, consecutive sides of a piece differ by the formal exterior angle, sides of two pieces on the same segment differ by $(3,0)$, and the sides of $\Delta$ have the formal directions $(0,0),(2,0),(4,0)$.

*Proof.* Think of the complement of $\Delta$ as one more piece, with formal angle $(3,0)$ at vertices on the sides of $\Delta$ and $(5,0)$ at its corners. Going around a vertex through the pieces changes the formal direction by the sum of the formal angles. At a vertex the real angles sum to a multiple of $60$ degrees; if it is balanced, the formal sum is $(6,0)=0$ (the $\tau$-parts cancel, and the coefficient of $60$ is the real sum divided by $60$). So there is no monodromy around any vertex. The sphere is simply connected; so formal directions can be chosen consistently on all pieces, starting from the side of $\Delta$ with direction $(0,0)$. ∎

**Lemma 4 (identity).** If all vertices are balanced, there are integers $N_1,N_{-1}$, each a sum of $n$ signs, with $|N_1N_{-1}|=3n$.

*Proof.* For $t\in\{1,-1\}$ let $\chi(k,m)=(-1)^kt^m$; this is a homomorphism on $\mathbb Z/6\times\mathbb Z$, and $\chi(3,0)=-1$. For a polygon with formal directions let $F(P)=\sum(\text{length of side})\,\chi(\text{direction})$ over its sides, traversed counterclockwise. On a segment inside $\Delta$ the two adjacent pieces have opposite values of $\chi$, so their contributions cancel. Hence $\sum_jF(T_j)=F(\Delta)=L(1+\chi(2,0)+\chi(4,0))=3L$, where $L$ is the side of $\Delta$.

Let $c_j=\chi(\text{direction of the first side below})\in\{1,-1\}$. We compute $F(T_j)$ for a direct copy; a reflected copy gives the same expression with $t^{-1}=t$ in place of $t$ (up to sign), hence the same value.
(Q) $A=60$, $B=\theta$, $C=120$, $D=180-\theta$, sides $AB=p$, $BC=q$, $CD=r$, $DA=s$, first side $AB$: the directions relative to $AB$ are $0$, $180-\theta$, $240-\theta$, $240$, so $F=c_j(p+s+(r-q)t)$.
(T1) $A=60$, $B=\beta$, $C=120-\beta$, sides $AB=c$, $BC=a$, $CA=b$: directions $0$, $180-\beta$, $240$, so $F=c_j(b+c-at)$.
(T2) $A=120$, $B=\alpha$, $C=60-\alpha$: directions $0$, $180-\alpha$, $300$, so $F=c_j(c-b-at)$.
So with $N_t=\sum_jc_j$ (computed for $t$; signs of reflected copies included) we get $N_1u_1=3L$ and $N_{-1}u_{-1}=3L$, where $u_{\pm1}=p+s\pm(r-q)$, $b+c\mp a$, $c-b\mp a$, respectively.

The products are $u_1u_{-1}=(p+s)^2-(r-q)^2$. Since $A+C=180$, the diagonal $BD$ satisfies $p^2+s^2-ps=BD^2=q^2+r^2+qr$, and so $u_1u_{-1}=3(ps+qr)$. The area of $Q$ is $\frac{\sqrt3}4(ps+qr)$, and $n\cdot$area $=\frac{\sqrt3}4L^2$. So $u_1u_{-1}=3L^2/n$. In case (T1), $u_1u_{-1}=(b+c)^2-a^2=3bc$ by the law of cosines, and the area is $\frac{\sqrt3}4bc$; in case (T2), $u_1u_{-1}=(c-b)^2-a^2=-3bc$ and the area is again $\frac{\sqrt3}4bc$. In all cases $|N_1N_{-1}|\cdot3L^2/n=9L^2$. ∎

**Proof of Statement 6(b).** *Balanced vertices.* In (T1) and (T2), $\tau$ is an irrational multiple of $180$ degrees. At a vertex with $i$ angles $\tau$ and $j$ partners, $(i-j)\tau$ is an integer multiple of $60$, so $i=j$. In (Q) let $i>j$ at some vertex. Then $(i-j)\theta$ is $S-180j-60e$ with $S\in\{60,180,360\}$ and $e\ge0$, so $\theta=60a/k$ with integers $1\le a\le6$, $k\ge1$. If $i<j$ at some vertex, then in the same way $180-\theta=60a'/k'$ with $1\le a'\le6$, $k'\ge1$. Both kinds of vertices would occur, because $\theta$ and $180-\theta$ occur equally often in total. By symmetry let $\theta\le90$. Then $60a'/k'\ge90$, so $k'\le4$, and $60a'/k'\in\{90,100,120,150\}$, that is, $\theta\in\{30,60,80,90\}$. These values, and by symmetry $100,120,150$, are excluded in Statement 6(b). So all vertices are balanced.

*Conclusion.* By Lemma 4, $|N_1N_{-1}|=3n$, where $N_1$ and $N_{-1}$ are sums of $n$ signs, so both have the parity of $n$. If $n\equiv2\pmod4$, both are even and $4$ divides $3n$, a contradiction. ∎

## 6. Disclosure

Until this version only `blind_statements_A2.md`, `blind_statements_A.md`, the sheet N230 and the rules were read. No literature search was made. The level-2 hints file is opened after this version (10:25 PT).

Curated by Paata Ivanisvili

# N230 — An equilateral triangle cannot be cut into $p$ congruent convex polygons when $p\ge5$ is prime

Problem N230 (catalog id W001-Q2), constructor A. Started 04:34 PT, this version 07:29 PT, 22 December 2026.

**Status: PROVED.** For every prime $p\ge5$ there is no dissection of an equilateral triangle into $p$ pairwise congruent convex polygons (reflected copies allowed, pieces need not meet
edge to edge). In particular $7,11,13,17,19$ are not possible with convex pieces, and infinitely many numbers are not possible with convex pieces. The proof is by hand except for three finite
computations in exact arithmetic (Sections 3.3, 7.2–7.3 and 8.4; scripts in `code_A/`, together about three minutes). For $n=7$ there is a second, independent proof by a complete enumeration (Section 9).
*Not claimed:* anything about non-convex or disconnected pieces, or about composite numbers of convex pieces. For triangular pieces the result is a theorem of M. Beeson; Section 5 contains a short independent proof.

## Claims

> **Definitions.** Let $\Delta$ be a closed equilateral triangle. A *dissection of $\Delta$ into $n$ congruent convex pieces* is a representation $\Delta=T_1\cup\dots\cup T_n$ by convex polygons with
> pairwise disjoint interiors such that any two of them are congruent; reflections are allowed, and the pieces need not meet edge to edge.
>
> **Claim 1 (main).** Let $p\ge5$ be a prime number. There is no dissection of an equilateral triangle into $p$ congruent convex pieces.
>
> **Claim 2 (angles, every $n$).** Suppose that $\Delta$ is dissected into $n\ge2$ congruent convex $k$-gons. Then $k\le5$, and the angles of the pieces are, in some order and in degrees:
> * $k=3$: $\{60,\beta,120-\beta\}$, or $\{120,\alpha,60-\alpha\}$, or one of $\{30,45,105\}$, $\{12,72,96\}$, $\{30,40,110\}$;
> * $k=4$: $\{60,120,\theta,180-\theta\}$, or one of
>   $\{30,90,120,120\}$, $\{60,60,90,150\}$, $\{15,90,120,135\}$, $\{30,45,120,165\}$, $\{45,60,105,150\}$, $\{60,75,90,135\}$, $\{20,80,120,140\}$, $\{40,60,100,160\}$, $\{60,72,96,132\}$;
> * $k=5$: $\{60,120,x,y,z\}$ with $x+y+z=360$, or $\{30,90,120,135,165\}$, or $\{60,90,105,135,150\}$.
>
> **Claim 3 ($n=7$, second proof).** A complete enumeration of all combinatorial types with exact linear algebra shows directly that there is no dissection into $7$ congruent convex pieces (and none into $5$).

**Corollary.** The prime numbers $p$ for which an equilateral triangle can be divided into $p$ congruent convex pieces are $2$ and $3$.

## Claim ledger

| claim | status |
|---|---|
| Claim 1 | [proved]; uses exact computations at Proposition 3.3 (pentagon angles), Section 7.2 and Lemma 7.2, and Lemma 8.5 |
| Claim 2, $k=3$ and $k=4$ | [proved] by hand (four small weight certificates can be checked by eye or by `sporadic.py`) |
| Claim 2, $k=5$ | [proved], computer-assisted (`pentagon_angles.py`, exact rational arithmetic) |
| Claim 3 | [proved], computer-assisted (`types.cpp`, `search.cpp`) |
| Corollary | [proved] (for 2 and 3: halves; three kites) |

**Idea.** (1) Counting angles leaves few possible sets of angles. (2) A homomorphism $\chi$ of the group of directions with $\chi(-1)=-1$, $\chi(e^{2\pi i/3})=1$, summed over the boundaries of all
pieces, gives an identity (sum of $\chi$ over the rotations of the pieces)$\,\times\,$(linear form in the side lengths)$\,=3L$. The area is a quadratic form in the side lengths, and $L^2=p\cdot$area. For a
prime $p$ this forces either that all pieces have the same value of $\chi$, and then all vertex figures are determined and lead to a contradiction, or that the side lengths satisfy no short integer
relation, and then the dissection could be deformed, which is impossible because the area identity is rigid.

## 1. Counting, walls, rigidity

Angles are in degrees unless another unit is announced. $\zeta=e^{i\pi/3}$, $\omega=e^{2\pi i/3}$.

**1.1 Notation.** $\Delta$ has side $L$ and is dissected into $n\ge2$ pieces, all congruent to a convex $k$-gon $Q$, $k\ge3$, all of whose angles are less than $180$. The corners of $Q$ are numbered
$1,\dots,k$ counterclockwise, $\alpha_j$ is the angle at the corner $j$, and *side $j$* joins the corners $j$ and $j+1$ (numbers modulo $k$); its length is $s_j>0$, $s=(s_1,\dots,s_k)$. For every piece $T$ we fix an isometry
$Q\to T$; $T$ is *direct* if it preserves the orientation and *reflected* otherwise. Corners and sides of $T$ get the numbers of $Q$.

A *vertex* is a point that is a corner of some piece. A piece that contains the vertex $v$, but not as a corner, contains it in the relative interior of a side; we say that it is *flat at $v$*. At an inner vertex at most one piece is
flat. The vertices are of three kinds: the three corners of $\Delta$ (angle sum $\tau=60$); *half vertices*, that is, the vertices in the open sides of $\Delta$ and the inner vertices with a flat piece ($\tau=180$); *full vertices*, the other inner
vertices ($\tau=360$). Here $\tau=\tau(v)$ is the sum of the angles of the pieces that have a corner at $v$. Let $c(v)$ be the number of these pieces and $m(v)=(m_1,\dots,m_k)$ the *type* of $v$: $m_j$ is the number of corners with number $j$ at $v$. Then
$$\sum_v m(v)=n\,(1,\dots,1),\qquad m(v)\cdot\alpha=\tau(v). \tag{1.1}$$
Let $H,F$ be the numbers of half and full vertices. The *excess* $e(v)$ is $c(v)-1$, $c(v)-2$, $c(v)-3$ at corners of $\Delta$, half vertices, full vertices; it is $\ge0$ because all angles are $<180$. Let $E=\sum_ve(v)$.

**Lemma 1.1.** $F=n(k-4)+1+E$ and $H=n(6-k)-3-2E$. Hence $k\le5$. If $k=4$, there is a full vertex with exactly three corners. If $k=5$, there are at least $n+1$ full vertices with exactly three corners.

*Proof.* The sum of all angles gives $n(k-2)=1+H+2F$; the number of all corners is $nk=3+2H+3F+E$. Eliminate $H$ or $F$. For $k\ge6$ we would get $H<0$. A full vertex with more than three corners contributes at least $1$ to $E$, so at least $F-E=n(k-4)+1$
full vertices have exactly three corners. $\square$

**1.2 Walls.** The union of the boundaries of the pieces inside $\Delta$ is divided by the vertices into *edges*; every edge is contained in a side of exactly two pieces, one on each side of the edge. At an inner half vertex $v$ the two edges that lie on the flat side at $v$ are called
continuations of each other. In this way the edges are joined to chains; consecutive edges of a chain have the same direction, so a chain is a segment. We call it a *wall*. Let $W$ be a wall, directed in one of its two directions. The pieces that have an edge of $W$ on
their boundary lie on the left or on the right of $W$. At an interior vertex of $W$ exactly one of these two sides of $W$ is flat, and the corners at this vertex lie on the other side. At an end of $W$ no piece is flat along $W$. So $W$ is the union of complete sides of
the left pieces, and also of complete sides of the right pieces. If $\Delta_j(W)$ is the number of sides $j$ on the left minus the number of sides $j$ on the right, then
$$\sum_{j=1}^k\Delta_j(W)\,s_j=0. \tag{1.2}$$
Similarly each of the three sides $S$ of $\Delta$ is the union of complete sides of pieces: $L=\sum_jx_j(S)s_j$. Every side of every piece lies on exactly one wall or on exactly one side of $\Delta$. A convex piece has at most one side on a given line, and it lies on one side of
this line. Both sides of a wall contain a piece. Therefore, for all walls $W$ and all $J\subset\{1,\dots,k\}$,
$$\sum_j|\Delta_j(W)|\le n,\qquad \Big|\sum_{j\in J}\Delta_j(W)\Big|\le n-1 . \tag{1.3}$$
We also use: *(1.4) if the corner number $j$ does not occur at corners of $\Delta$ and at half vertices, then a side that ends at a corner $j$ does not lie on $\partial\Delta$, and this corner is at an end of the wall that contains the side.* (The interior vertices of a wall
are half vertices.) So on the left of a wall at most two sides end at such corners, and the same holds on the right.

**1.3 Rigidity.** Let $u_1=1$, $u_{j+1}=u_je^{i(180^\circ-\alpha_{j+1})}$; these are the directions of the sides of $Q$, traversed counterclockwise, if $Q$ is suitably rotated. Let $\mathcal C=\{v\in\mathbb R^k:\sum_jv_ju_j=0\}$ (dimension $k-2$) and let
$\mathcal V$ be the set of all $v\in\mathbb R^k$ with $\sum_j\Delta_j(W)v_j=0$ for all walls $W$. Then $s\in\mathcal C\cap\mathcal V$. For $v\in\mathcal C$ let
$$A(v)=\frac{2}{\sqrt3}\sum_{i<j}v_iv_j\,\mathrm{Im}(\bar u_iu_j),\qquad\text{so } A(v)=\text{area}/(\sqrt3/4)\text{ if }v\text{ is the vector of sides of a polygon with the directions }u_j. \tag{1.5}$$
In particular $nA(s)=L^2$.

**Lemma 1.2 (rigidity).** $\mathcal C\cap\mathcal V=\mathbb Rs$.

*Proof.* Let $v\in\mathcal C\cap\mathcal V$. For small real $\varepsilon$ there is a convex polygon $Q_\varepsilon$ with the angles of $Q$ and the sides $s+\varepsilon v$. Replace every piece by the corresponding copy of $Q_\varepsilon$, with the same directions of the sides, and glue these copies along the walls in the
same pattern: by (1.2) for $s+\varepsilon v$ the left and the right side of each wall still have the same length, and for small $\varepsilon$ the vertices on a wall keep their order (at an interior vertex of a wall exactly one side is flat, so a division point of the left side never coincides with one of the right side). So the pattern of cells does not change. All angles are unchanged, so the angle sum is still $360$ at all inner vertices ($180$ on one side of a flat piece) and
$180$, $60$ at the vertices on the boundary. We get a flat closed disc whose boundary consists of three straight segments with angles $60$. Its developing map is a local homeomorphism into the plane that maps the boundary bijectively onto the boundary of an equilateral triangle; the number of preimages of a point not on this curve is its winding number, so the map is a bijection onto this triangle. So $nA(s+\varepsilon v)=L_\varepsilon^2$, where $L_\varepsilon=L+\varepsilon L(v)$ depends affinely on $\varepsilon$.
Comparing coefficients, $nA(s)=L^2$, $nA(s,v)=L\,L(v)$, $nA(v)=L(v)^2$, where $A(\cdot,\cdot)$ is the symmetric bilinear form of $A$. Put $w=v-\frac{L(v)}Ls$. Then $w\in\mathcal C$ and $A(s,w)=A(w)=0$, so $A(s,s+\varepsilon w)=A(s)=A(s+\varepsilon w)$. By Minkowski's inequality for mixed areas, $A(s,t)^2\ge A(s)A(t)$ for convex
polygons $s,t$ with the same directions of the sides, with equality only for homothetic polygons. So $Q$ and the polygon with sides $s+\varepsilon w$ are homothetic and have the same area; hence $w=0$. $\square$

**Lemma 1.3.** Let $K\subset\mathbb R$ be a field such that $\mathcal C$ is defined by linear equations with coefficients in $K$. Then $s_j/L\in K$ for all $j$.

*Proof.* $\mathcal C\cap\mathcal V$ is defined by linear equations over $K$ and has dimension $1$ over $\mathbb R$, so $s$ is a real multiple of a vector $s'\in K^k$, and $L=\sum x_js_j$ is the same multiple of $\sum x_js_j'\in K$. $\square$

## 2. Multipliers

**2.1 Definition.** Complex numbers $c_1,\dots,c_k$ of modulus $1$ form a *multiplier* of the dissection if (M0) $c_1\cdots c_k=(-1)^k$, and (M1) for every vertex $v$ the product $\prod_jc_j^{m_j(v)}$ equals $1$ if $v$ is a full vertex and $-1$ otherwise.

*Example A.* Let $G$ be the group generated by $\zeta$ and $e^{i\alpha_1},\dots,e^{i\alpha_k}$, and let $\chi:G\to\{|z|=1\}$ be a homomorphism with $\chi(\zeta)=-1$. Then $\chi(-1)=\chi(\zeta)^3=-1$ and $c_j=\chi(e^{i\alpha_j})$ is a multiplier, because the sum of the angles of $Q$ is $(k-2)180$.

**Lemma 2.1.** Let $c$ be a multiplier. There is exactly one way to assign to every side $j$ of every piece $T$ a number $\chi_T(j)$ of modulus $1$ such that
(a) $\chi_T(j+1)=-\chi_T(j)c_{j+1}^{-1}$ if $T$ is direct, $\chi_T(j+1)=-\chi_T(j)c_{j+1}$ if $T$ is reflected; (b) if a side $j$ of $T$ and a side $j'$ of $T'$ contain the same edge, then $\chi_{T'}(j')=-\chi_T(j)$; (c) $\chi_T(j)=1$ for all sides on $\partial\Delta$.
In Example A, if the sides of $\Delta$, traversed counterclockwise, have the directions $1,\omega,\omega^2$, then $\chi_T(j)=\chi(u)$, where $u$ is the direction of the side $j$ of $T$, traversed counterclockwise around $T$.

*Proof.* For a directed edge $e$ put $\chi(e)=\chi_T(j)$ if the piece $T$ on the left of $e$ has $e$ on its side $j$, and $\chi(-e)=-\chi(e)$ (this is (b)). Then (a) says for direct and for reflected pieces: if the corner $j$ of a piece at $v$ lies between the edges $e,e'$ starting at $v$, and $e'$ arises from $e$ by
the counterclockwise rotation by $\alpha_j$, then $\chi(e')=c_j\chi(e)$. By (M0) this is consistent around every piece. By (M1) it is consistent around every inner vertex: around a full vertex the product is $1$; at a half vertex with the flat piece $T_0$ the last edge is opposite to the first one, the product is $-1$, and this is what
$T_0$ requires. By (M0) only the numbers $\chi_T(1)$ are free, and (b) prescribes the quotient of these numbers for two pieces with a common edge; a closed path in $\Delta$ that avoids the vertices is composed of loops around inner vertices, for which the product of the quotients is $1$. So the values are determined by one of them without contradiction. By (M1) for the vertices on $\partial\Delta$ all sides on $\partial\Delta$ have the same value; normalize it to $1$. In Example A all directions $u$ lie in $G$ (they arise from $1,\omega,\omega^2$ by multiplication with $-1$ and $e^{\pm i\alpha_j}$, since the pieces are connected through edges), and the numbers $\chi(u)$ have the properties (a), (b), (c), because $\chi(\omega)=1$. $\square$

**2.2 The basic identity.** Put $\eta_1=1$, $\eta_{j+1}=-\eta_jc_{j+1}^{-1}$, and $\kappa_T=\chi_T(1)$. Then $\chi_T(j)=\kappa_T\eta_j$ for direct and $\chi_T(j)=\kappa_T\bar\eta_j$ for reflected pieces. In Example A, $\eta_j=\chi(u_j)$. Give each wall $W$ a direction and let $\chi(W)$ be the value of its edges in this direction (it is the same for all edges of $W$, because consecutive edges lie on the same side of a flat piece). The sides of the
left pieces on $W$ have the value $\chi(W)$, those of the right pieces $-\chi(W)$. So for every $j$
$$\sum_T\chi_T(j)=\sum_W\chi(W)\Delta_j(W)+b_j,\qquad b_j=\text{number of sides }j\text{ on }\partial\Delta. \tag{2.1}$$
Let $P=\sum_{T\text{ direct}}\kappa_T$, $R=\sum_{T\text{ reflected}}\kappa_T$ and $\ell(v)=\sum_j\eta_jv_j$, $\bar\ell(v)=\sum_j\bar\eta_jv_j$. Multiply (2.1) by $v_j$ and add: for $v\in\mathcal V$, $P\ell(v)+R\bar\ell(v)=\sum_jb_jv_j$. For $v=s$,
$$P\,\ell(s)+R\,\overline{\ell(s)}=3L. \tag{2.2}$$
If all $c_j=\pm1$, then all $\eta_j,\kappa_T=\pm1$ and
$$N\,\ell(s)=3L,\qquad N=\sum_T\kappa_T\in\mathbb Z,\quad 0<|N|\le n. \tag{2.3}$$

**Lemma 2.2 (equal signs).** Let $c_j=\pm1$ and $|N|=n$, so that $\chi_T(j)=\eta_j':=\kappa\eta_j$ for all pieces $T$, with a fixed $\kappa=\pm1$. Call side number $j$ positive or negative according to the sign of $\eta'_j$, and let $\mu_j\in\{0,1,2\}$ be the number of negative sides of $Q$ at the corner $j$. Then:
(i) The sides on $\partial\Delta$ are positive. Of the two sides of a wall one consists of positive, the other of negative sides of pieces.
(ii) The sum of $\mu$ over the corners at $v$ is $c(v)$ if $v$ is full, $c(v)-1$ if $v\in\partial\Delta$ or if $v$ is an inner half vertex with a negative flat side, and $c(v)+1$ if $v$ is an inner half vertex with a positive flat side.
(iii) Suppose that all $\mu_j\le1$. Then at a full vertex all corners have $\mu=1$; at every other vertex exactly one corner has $\mu=0$; the flat sides inside $\Delta$ are negative; and every wall contains exactly one negative side.

*Proof.* (i) is (b), (c) of Lemma 2.1. (ii) Consider the rays that separate consecutive corners at $v$: there are $c(v)$ of them at a full vertex and $c(v)-1$ otherwise, and along each of them one of the two adjacent sides is negative and one is positive. At vertices that are not full there are two more sides, along the boundary line; they are positive on
$\partial\Delta$ and next to a negative flat side, and negative next to a positive flat side. (iii) The value $c(v)+1$ is impossible, so all flat sides are negative. If two negative sides of pieces met at an interior vertex of a wall, the side opposite to them, which is positive, would be flat there. $\square$

**2.3 Angles that are multiples of $30$.** Then $u\mapsto u^3$ is a homomorphism as in Example A: $c=i,-1,-i,1,i$ for the angles $30,60,90,120,150$. Here $\kappa_T\in\{\pm1,\pm i\}$ and $P,R\in\mathbb Z[i]$. Write $P+R=a_1+ia_2$, $P-R=a_3+ia_4$, $\ell(s)=\ell_1+i\ell_2$ with real $\ell_1,\ell_2$. Then (2.2) says
$$a_1\ell_1-a_4\ell_2=3L,\qquad a_2\ell_1+a_3\ell_2=0. \tag{2.4}$$

**Lemma 2.3 (parity).** Let all angles be multiples of $30$ and let $n$ be odd. Then $\ell_1$ and $\ell_2$ are linearly dependent over $\mathbb Q$.

*Proof.* Otherwise $a_2=a_3=0$, so $P=\frac12(a_1+ia_4)$ and $R=\frac12(a_1-ia_4)=\bar P$. Since $\kappa_T\in\{\pm1,\pm i\}$, the number of direct pieces is $\equiv\mathrm{Re}P+\mathrm{Im}P$ and the number of reflected pieces is $\equiv\mathrm{Re}R+\mathrm{Im}R\equiv\mathrm{Re}P+\mathrm{Im}P\pmod2$. So $n$ is even. $\square$

## 3. The angles (proof of Claim 2)

**In this section the unit of angle is $60^\circ$.** So $\sum\alpha_j=3(k-2)$, $0<\alpha_j<3$, and the types satisfy $m\cdot\alpha=\tau$ with $\tau=1$ (corner of $\Delta$), $3$ (half), $6$ (full). We only use Lemma 1.1 and the following consequence of (1.1): $\alpha$ is *balanced*, that is, there are finitely many vectors
$m(v)\in\mathbb Z_{\ge0}^k$ with $m(v)\cdot\alpha\in\{1,3,6\}$, three of them with the value $1$, whose sum is a multiple of $(1,\dots,1)$. Hence:

*(3.1) If $w\in\mathbb R^k$ and $\sum w_j=0$, then $\sum_vw\cdot m(v)=0$.*

By a corner vertex we mean a corner of $\Delta$. In the proofs of Propositions 3.1 and 3.2 the letters $k,l,m,\dots$ denote numbers of corners at a vertex, not the number of sides of $Q$. In particular some angle is $\le1$. For $k=4$ we also use that there is a full vertex with exactly three corners, and for $k=5$ that there are more than $n$ of them (Lemma 1.1). We write $D$, $t$ for integers.

### 3.1 Triangles

**Proposition 3.1.** Let $k=3$ and $a\le b\le c$ be the angles. If none of them is $1$ or $2$, then in degrees they are $30,45,105$ or $12,72,96$ or $30,40,110$.

*Proof.* Let $(k,l,m)$ be the numbers of the angles $a,b,c$ at a vertex. Since $c=3-a-b$, $(k-m)a+(l-m)b=\tau-3m$. By (3.1) the sum of the left sides over all vertices is $0$. We have $c>1$, so the corner vertices have $m=0$ and contribute $1$ each. So there is a vertex with $3m>\tau$; it is a half vertex with $m=2$ or a full vertex with $m\ge3$. In the
first case $(2k,2l,4)$ has the value $6$. Hence there are $k,l\ge0$ and $m\ge3$ with
$$ka+lb+mc=6. \tag{3.2}$$
$m\ge6$ is impossible as $c>1$. If $m=5$, then $b\le c\le\frac65$, $a\ge\frac35$; but the corner vertices contain only angles $<1$, so at least two angles, and one of them is $\le\frac12$, a contradiction. So $m\in\{3,4\}$. Let $q=3m-6\in\{3,6\}$, and let $(m_1,m_2,0)$ be the type of a corner vertex, $m_1a+m_2b=1$. From (3.2), $(m-k)a+(m-l)b=q$, so
$$(m-k-qm_1)a+(m-l-qm_2)b=0. \tag{3.3}$$
If both coefficients vanish, then $m=3$ and $(m_1,m_2)\in\{(1,0),(0,1),(1,1)\}$, so $a=1$ or $b=1$ or $a+b=1$, $c=2$; excluded. If the first coefficient is positive, then $m_1=0$, $b=1/m_2$ and, as $a\le b$, $qm_2+l-m\le m-k$; so $qm_2\le2m$, hence $m_2=1$ ($b=1$, excluded) or $m=3,m_2=2,k=l=0$, $a=b=\frac12$, $c=2$, excluded. So the second coefficient is
positive: $m_2=0$, $a=1/r$ with $r=m_1\ge2$, $l<m$, and
$$(m-l)\,b=(k+qr-m)/r,\qquad b\le\tfrac32-\tfrac1{2r}\ \ (\text{from }b\le c). \tag{3.4}$$
*$m=4$:* (3.4) gives $4+l\ge3lr+2k$, so $l=0$, $k\le2$. *$m=3$, $l=2$:* $3r\le5-2k$, impossible. *$m=3$, $l=1$:* $k\le2$. With $\nu=\frac1{4r}$ these cases give
$$a=4\nu,\quad b=\tfrac32-\beta\nu,\quad c=\tfrac32-\gamma\nu,\qquad(\beta,\gamma)\in\{(4,0),(3,1),(2,2),(6,-2)\}. \tag{3.5}$$
*$m=3$, $l=0$:* $b=1-\frac{3-k}{3r}$, $c=2-\frac k{3r}$ with $1\le k$, $k\ne3$, $2k\le3r+3$ (family $A_{r,k}$; $k=0,3$ give $c=2$, $b=1$).

*Family (3.5).* We have $b>1$, except for $(6,-2)$ with $r=2$ ($b=\frac34$: this is $30,45,105$) and the excluded cases $b=1$, namely $(4,0)$ with $r=2$ and $(6,-2)$ with $r=3$. So let $b>1$; the corner vertices contain $r$ angles $a$. For any vertex with numbers $(k,l,m)$ let $f=4k-\beta l-\gamma m$ and $D=\frac23\tau-(l+m)$. Then
$f=6rD$ (use $1/\nu=4r$), and $f=4r$ at the corner vertices. By (3.1) $\sum f=0$, so $\sum D=-2$ over the half and full vertices, and there is one with $D<0$: $l+m=\frac23\tau+|D|$ and $\beta l+\gamma m=4k+6r|D|$, $\tau\in\{3,6\}$.
$(4,0)$: $2l=2k+3r|D|$ and $l\le\frac23\tau+|D|$ give $(3r-2)|D|\le\frac43\tau\le8$; since $r\ge3$, $r=3$, $|D|=1$, $2l=2k+9$, impossible.
$(3,1)$: $2l=4k+(6r-1)|D|-\frac23\tau$, so $(2r-1)|D|\le\frac23\tau\le4$, $r=2$, $|D|=1$, $\tau=6$, $2l=4k+7$, impossible.
$(2,2)$: $(3r-1)|D|=\frac23\tau-2k\le4$, impossible.
$(6,-2)$: $4l=2k+(3r+1)|D|+\frac23\tau$, so $(r-1)|D|\le\frac23\tau\le4$; $r\ge4$ gives $|D|=1$, $\tau=6$ and $4l=2k+3r+5$, so $r=5$ (for $r=4$ parity), $b=\frac65$, $c=\frac85$: this is $12,72,96$.

*Family $A_{r,k_0}$* (write $k_0$ for the parameter): $u=\frac1{3r}$, $a=3u$, $b=1-(3-k_0)u$, $c=2-k_0u$. For a vertex with numbers $(k,l,m)$ let $t=\tau-l-2m$; then $f:=3k+(k_0-3)l-k_0m=3rt$ and $\sum f=0$. At a corner vertex $m=0$; if $l=1$, then $b<1$ and $3k=3-k_0$, $k_0\in\{1,2\}$, impossible; $l\ge2$ is impossible as $b\ge\frac23$. So $l=0$, $t=1$ there, and
there is a half or full vertex with $t<0$:
$$l+2m=\tau+|t|,\qquad k_0m=3k+(k_0-3)l+3r|t|. \tag{3.6}$$
Note $c\ge\frac32-\frac1{2r}\ge\frac54$ and $a<b$. We claim that then $(b,c)$ is of the form (3.5), or $r=2,k_0=1$, which is $30,40,110$.
*Half vertices, $\tau=3$.* $m=2$: $2c+b>3$, so $l=0$, $|t|=1$, $2k_0=3k+3r\le3r+3$, so $2k_0=3r$ ($(\beta,\gamma)=(4,0)$) or $2k_0=3r+3$ ($(2,2)$). $m=1$: $l\ge2$, but $2b+c=3+b-a>3$. $m=0$: $l\ge4$, $b\le\frac34$, so $3r\le12-4k_0$, $k_0=1,r=2$.
*Full vertices, $\tau=6$.* $m\ge5$: $5c>6$.
$m=4$: $l=|t|-2$. From $4c\le6$ we get $2k_0\ge3r$, so $b\ge\frac32-\frac1r\ge1$, hence $b>1$ and $4c+b>5+1$. So $l=0$, $|t|=2$, $4k_0=3k+6r\le6r+6$, $k\in\{0,2\}$ and again $2k_0=3r$ or $3r+3$.
$m=3$: $l=|t|$ and $3k_0=3k+(k_0-3)|t|+3r|t|$. $|t|=1$: $2k_0+3=3k+3r$, so $k_0=3\kappa$, $\kappa\ge2$, $r=2\kappa+1-k$ with $k\le2$ because $2k_0\le3r+3$; $k=0,1,2$ give $(\beta,\gamma)=(6,-2),(4,0),(2,2)$. $|t|=2$: $k_0+6=3k+6r$ and $2k_0\le3r+3$ give $9r\le15$. $|t|\ge3$: for $k_0\ge3$ the right side is $\ge3k_0-9+9r>3k_0$; for $k_0=1,2$ we get
$3\ge(3r-2)|t|$, $6\ge(3r-1)|t|$; all impossible.
$m=2$: $l=2+|t|$. $k_0\ge4$: the right side of (3.6) is $\ge3k_0-3>2k_0$. $k_0=1$: $(3r-2)|t|=6-3k$; $k_0=2$: $(3r-1)|t|=6-3k$; impossible for $r\ge2$.
$m=1$: $l=4+|t|$. $k_0\ge4$: the right side is $\ge5k_0-9>k_0$. $k_0=1$: $(3r-2)|t|=9-3k$; $k_0=2$: $(3r-1)|t|=6-3k$; impossible.
$m=0$: $l=6+|t|$, $(3-k_0)(6+|t|)=3k+3r|t|$, so $k_0\le2$. $k_0=2$: $(3r-1)|t|=6-3k$, impossible. $k_0=1$: $(3r-2)|t|=12-3k$, so $r=2$.
This proves the claim, and with the discussion of (3.5) the proposition. $\square$

### 3.2 Quadrilaterals

**Proposition 3.2.** Let $k=4$. Then the angles are $\{1,2,\theta,3-\theta\}$ (family $\mathcal F$; in degrees $\{60,120,\theta,180-\theta\}$) or one of the nine sets of Claim 2.

*Proof.* Call an angle *obtuse* if it is $>\frac32$. A half vertex has at most one obtuse corner, a full vertex at most three, a corner vertex none. If $o$ is the number of obtuse angles of $Q$, then $on\le H+3F=2n-1+F$ by Lemma 1.1, and $F\le n-1$ since $H=2n-1-2F\ge0$; so $o\le2$. Not all angles are $\le\frac32$, because one of them is $\le1$. So $o\in\{1,2\}$. Consider a full vertex with exactly three corners. If these are three
different corners of $Q$, the fourth angle would be $0$. So
$$\alpha_i=2\text{ for some }i,\quad\text{or}\quad 2\alpha_i+\alpha_j=6\text{ for some }i\ne j. \tag{3.7}$$

**Case I: one obtuse angle $P$**; the others are $x,y,z\le\frac32$. If $P=2$, then $x+y+z=4$ and one of them is $\le1$, so they are $1,\frac32,\frac32$: family $\mathcal F$. If $P\ne2$, then in (3.7) $\alpha_i=P$ (if $\alpha_i\le\frac32$, then $\alpha_j\ge3$). So for one of the other angles, say $x$, $P=3-\frac x2$ and $y+z=6-x-P=3-\frac x2$; hence $y,z\ge\frac32-\frac x2$. Let $(k,l,m,q)$ be the
numbers of $x,y,z,P$ at a vertex.

*I.1: $x<1$.* Then $y,z>1$, and the corner vertices contain only angles $x$; so $x=\frac1r$, $r\ge2$. Put $y=\frac32-\beta$, $z=\frac32-\gamma$, $\beta,\gamma\ge0$, $\beta+\gamma=\frac x2$, $\Lambda=\beta l+\gamma m+\frac x2q-xk$ and $D=l+m+2q-\frac23\tau$. Then $\Lambda=\frac32D$. At half and full vertices $\Lambda\le\frac x2(l+m+2q)\le\frac14(D+4)$, so $\frac32D\le\frac14(D+4)$, $D\le0$ and $\Lambda\le0$. At the corner vertices
$\Lambda=-1$. But $\sum\Lambda=0$ by (3.1). Contradiction.

*I.2: $x=1$.* $P=\frac52$; let $y\le z$, $y=\frac32-\beta$, $z=\frac32-\gamma$, $\beta+\gamma=\frac12$, $\frac14\le\beta\le\frac12$. $\beta=\frac12$ gives $\{60,60,90,150\}$. Let $\beta<\frac12$; then $y>1$ and the corner vertices have $\Lambda=-1$, with $\Lambda,D$ as before. By (3.1) $\sum D=2$ over the half and full vertices, so there is one with $D\ge1$. There
$\frac32D=\Lambda\le\beta(l+m)+\frac q2-k$ with $l+m=D+\frac23\tau-2q$ and $\beta<\frac12$; so $2D\le\frac23\tau-q-2k$, with strict inequality if $l+m>0$. $l+m=0$ would mean $D=2q-\frac23\tau\ge1$, so $q\ge2$ at a half vertex or $q\ge3$ at a full vertex, which is too much. Hence $2D<\frac23\tau-q-2k$; this gives $\tau=6$, $D=1$, $k=0$, $q\le1$, $l+m=5-2q$. If $q=1$: $l+m=3$, $\beta l+\gamma m=1$. If $q=0$: $l+m=5$, $\beta l+\gamma m=\frac32$. With $\gamma=\frac12-\beta$ and $\frac14\le\beta<\frac12$ the solutions are: $q=1$, $l=3$, $\beta=\frac13$; $q=0$, $l=4$, $\beta=\frac13$; $q=0$, $l=5$, $\beta=\frac3{10}$.
So in degrees the angles are $60,72,78,150$ or $60,70,80,150$. For $60,72,78,150$ all half and full types are $(3,0,0,0),(0,5,0,0),(1,0,0,2),(1,1,1,1),(1,2,2,0),(6,0,0,0)$; they satisfy $m_2\ge m_3$, so by (3.1) $m_2=m_3$ always, and $(0,5,0,0)$, the only type with $D\ge1$, does not occur. For $60,70,80,150$ the types are
$(3,0,0,0),(0,3,0,1),(0,4,1,0),(1,0,0,2),(1,1,1,1),(1,2,2,0),(2,0,3,0),(6,0,0,0)$, with $D=-2,1,1,0,0,0,-1,-4$ and $m_2-m_3=0,3,3,0,0,0,-3,0$. By (3.1) the type $(2,0,3,0)$ occurs as often as the second and third together, so $\sum D\le0$. Contradiction.

*I.3: $x>1$.* One of $y,z$ is $\le1$, say $y$. Then $z=3-\frac x2-y\ge2-\frac x2\ge\frac54$, so the corner vertices contain only angles $y=\frac1r$; since $y\ge\frac32-\frac x2\ge\frac34$, $y=1$. So the angles are $a=1$, $x=1+2\beta$, $z=\frac32-\beta$, $P=\frac52-\beta$ with $0<\beta\le\frac14$. Let now $(k,l,m,q)$ be the numbers of $a,x,z,P$, and $g=2l-m-q$. Then
$$\beta g=\tau-k-l-\tfrac32m-\tfrac52q,\qquad\sum g=0. \tag{3.8}$$
If $g=0$ at all vertices, then $\tau=k+4l+q$ and $m+q=2l$: the types are $k=1$, $k=3$, $k=6$ (other numbers $0$) and, for $l=1$, $(2,1,2,0),(1,1,1,1),(0,1,0,2)$. If the last three occur $y_0,y_1,y_2$ times, the numbers of $x$, $z$, $P$ give $y_0+y_1+y_2=2y_0+y_1=y_1+2y_2=n$; so $y_0=y_2$, and the number of $a$ is $\ge3+2y_0+y_1=3+n$. Contradiction. So there is a vertex with $g<0$. By (3.8) $\beta|g|$ is a positive multiple of $\frac12$,
and $\beta\le\frac14$, so $|g|\ge2$. *Half vertex:* $P+1>3$, $P<3$, so $q=0$ and $m=|g|+2l\ge2$; $m=2$ gives $l=0$, $k=2\beta$, impossible; $m\ge3$ is impossible because $3z\ge\frac{15}4$. *Full vertex:* $q\ge3$ is impossible. $q=2$: the other angles have the sum $1+2\beta<2$; they are $x$ alone ($g=0$), or $z$ alone and $\beta=\frac16$. $q=1$: the others have the sum $\frac72+\beta$, and $m\ge1+2l$; $l\ge1$ would need
$3z+x=\frac{11}2-\beta>\frac72+\beta$; so $l=0$ and $k=\frac72+\beta-m(\frac32-\beta)$: $m=1$: $k=2+2\beta$, no; $m=2$: $k=\frac12+3\beta$, $\beta=\frac16$; $m=3$: $k=4\beta-1$, $\beta=\frac14$; $m\ge4$: $4z\ge5>\frac72+\beta$. $q=0$: $m\ge2+2l$; $l\ge1$ would need $4z+x=7-2\beta>6$; so $l=0$, $k=6-m(\frac32-\beta)$: $m=2$: $k=3+2\beta$, no; $m=3$: $\beta=\frac16$; $m=4$: $\beta=\frac14$; $m\ge5$: $5z\ge\frac{25}4>6$. So $\beta=\frac14$, which is $\{60,75,90,135\}$, or $\beta=\frac16$, in
degrees $60,80,80,140$. In the last case let $\lambda=l+m$; the half and full types $(k,\lambda,q)$ are $(3,0,0)$, $(6,0,0)$, $(2,3,0)$, $(1,2,1)$, $(0,1,2)$. If the last three occur $y_1,y_2,y_3$ times, then $3y_1+2y_2+y_3=2n$ and $y_2+2y_3=n$, so $y_1=y_3$ and the number of angles $60$ is $\ge3+2y_1+y_2=3+n$. Contradiction.

**Case II: two obtuse angles $P\ge Q$**; the others are $a,b\le\frac32$, and $\min(a,b)\le1$. In (3.7) $\alpha_i$ is obtuse. If $2Q+c=6$ with $c\in\{a,b\}$ and $d$ the other one, then $Q=6-Q-c=P+d>P$, impossible. So one of the following holds:
II.1 $P=2$; II.2 $Q=2<P$; II.3 $2P+Q=6$, $P\neq2$; II.4 $2Q+P=6$, $Q\ne2$; II.5 $2P+c=6$ with $c\in\{a,b\}$, and none of the preceding. Let $(k,l,j,i)$ be the numbers of $a,b,Q,P$ at a vertex.

*II.1: $P=2$.* $a+b=4-Q\ge2$, so $a,b\ge\frac12$. A corner vertex contains one angle $1$, and then the other small angle is $3-Q$ (family $\mathcal F$), or two angles $\frac12$ with the same number (as $a+b\ge2$); then the other one is $\frac32$ and $Q=2$: $\{30,90,120,120\}$.

*II.2: $Q=2<P$.* Let $\sigma=a+b=4-P\in(1,2)$. At every vertex
$$(k-i)a+(l-i)b=\tau-4i-2j. \tag{3.9}$$
By (3.1) the sum of the left sides is $0$, and the corner vertices contribute $1$. So there is a half or full vertex with $4i+2j>\tau$. Its left side is $\ge-i\sigma>-2i$, so $2i+2j<\tau$. This leaves $\tau=3$, $i=1$, $j=0$ and $\tau=6$, $i=2$, $j=0$. In both cases (double the first one) there are $k,l\ge0$ with $ka+lb=2a+2b-2$. Let $m_1a+m_2b=1$ at a corner vertex. Then
$$(k+2m_1-2)a+(l+2m_2-2)b=0. \tag{3.10}$$
If both coefficients vanish, then $(m_1,m_2)=(1,0),(0,1)$, i.e. $a=1$ or $b=1$ (family $\mathcal F$), or $(1,1)$, $\sigma=1$, excluded. Otherwise let the second coefficient be negative (exchange $a,b$ if necessary): $m_2=0$, $l\le1$, $a=\frac1r$, $r=m_1$, and we may assume $r\ge2$.
If $l=1$: $b=2+\frac{k-2}r\le\frac32$, so $k=0$, $r\le4$ or $k=1$, $r=2$; $r=2$ gives $b=1$ ($\mathcal F$) and $b=\frac32$, $\sigma=2$ (excluded); $r=3,4$ give $\{20,80,120,140\}$ and $\{15,90,120,135\}$.
If $l=0$: $b=1+\frac{k-2}{2r}$ with $k\ge1$ (because $\sigma>1$); write $k_0$ for this $k$. $k_0=2$ is in $\mathcal F$. With $u=\frac1{2r}$ we have $a=2u$, $b=1+(k_0-2)u$, $P=3-k_0u$; $b\le\frac32$ and $P>2$ give $k_0\le r+2$, $k_0<2r$. For the numbers $(k,l,j,i)$ at any vertex let $t=\tau-l-2j-3i$. Then
$$f:=2k+(k_0-2)l-k_0i=2rt,\qquad\sum f=0. \tag{3.11}$$
At corner vertices $l=0$ and $t=1$ (for $k_0\ge3$ since $b>1$; for $k_0=1$ since $b=1-u\ge\frac34$ and $1-b=u$ is not a multiple of $2u$). So there is a half or full vertex with $t<0$: $l+2j+3i=\tau+|t|$ and $k_0i=2k+(k_0-2)l+2r|t|$.
Let $k_0\ge3$. Then $i\ge1$, and $i=1$ is impossible because $k_0<2r$; $i\geq3$ is impossible because $P>2$. So $i=2$, $\tau=6$, $l+2j=|t|$. $l=0$: $|t|=2j\ge2$, $2k_0\ge4r$, no. $l=1$: $k_0+2=2k+2r|t|$, and $k_0<2r$ gives $|t|=1$, $k=0$, $k_0=2r-2\le r+2$, so $r\le4$: $r=3,4$ are the two sets found above ($r\ge3$ since $k_0\ge3$). $l=2$: $4=2k+2r|t|$, $|t|\ge2$, no. $l\ge3$: $3(k_0-2)\le2k_0-6r$, no.
Let $k_0=1$. Then $l+i=2k+2r|t|$, so $(2r-1)|t|=\tau-2(i+j+k)$. For $\tau=3$ this gives $r=2$; for $\tau=6$ the right side is even and $\le6$, so again $r=2$ ($r=3$ would give $5|t|\in\{2,4,6\}$). So $r=2$: $\{30,45,120,165\}$.

*II.3: $2P+Q=6$, $P\ne2$.* As $P\ge Q$, $P>2$; $a+b=6-P-Q=P$, and $Q=6-2P>\frac32$ gives $P<\frac94$; so $a,b\ge P-\frac32>\frac12$. As $a+b>1$, a corner vertex contains one angle $1$, say $a=1$, $b=P-1\in(1,\frac54)$, $Q=4-2b$. With $g=l-2j+i$: $gb=\tau-k-4j-i$ and $\sum g=0$. If always $g=0$, the types are $k=1,3,6$ and $(2,2,1,0),(1,1,1,1),(0,0,1,2)$, and we get a contradiction as in I.3: the numbers $y_0,y_1,y_2$ of the last three
satisfy $y_0+y_1+y_2=2y_0+y_1=y_1+2y_2=n$, and the number of $a$ is $\ge3+2y_0+y_1$. So some vertex has $g>0$, and $b=M/g$ with an integer $M\le6$ and $1<M/g<\frac54$. Then $M-g\ge1$, $g>4$, so $g=5$, $M=6$, $b=\frac65$: $\{60,72,96,132\}$.

*II.4: $2Q+P=6$, $Q\ne2$.* Then $\frac32<Q<2<P$, $a+b=Q>1$. So at a corner vertex not both $a,b$ occur; say $a=\frac1r$; $b=Q-a\le\frac32$. For all vertices
$$(k-l)a+(l+j-2i)Q=\tau-6i,\qquad\sum(k-l)=\sum(l+j-2i)=0. \tag{3.12}$$
*$r\ge2$.* Then $b=Q-a>1$, so $k=r$, $l=0$ at the corner vertices, and there is a half or full vertex with $l>k$. Since $P>2$, $i\le2$.
$i=2$: the other angles have the sum $6-2P=4Q-6<2$; as $b>1$, $l=1$, $k=j=0$, $b=4Q-6$, $Q=2-\frac a3$.
$i=1$, $\tau=3$: the others have the sum $3-P=2Q-3<1$, no. $i=1$, $\tau=6$: $ka+lb+jQ=2Q$. $l\ge4$: $4b>4>2Q$. $l=3$: $(1+j)Q=(3-k)a\le\frac32$, no. $l=2$: $jQ=(2-k)a>0$, so $Q\le1$, no. $l=1$: $(j-1)Q=a$, no.
$i=0$, $\tau=3$: $l+j\le2$ and $(l+j)Q=3+(l-k)a$, so $l+j=2$, $Q=\frac32+\frac{(l-k)a}2$, $l-k\in\{1,2\}$.
$i=0$, $\tau=6$: $l+j\le5$, $(l+j)Q=6+(l-k)a$, so $l+j\ge4$; $l+j=4$: $Q=\frac32+\frac{(l-k)a}4$; $l+j=5$: $Q>\frac32$ gives $(l-k)a>\frac32$, so $a=\frac12$, $l-k\in\{4,5\}$ or $a=\frac13$, $l-k=5$.
So $Q=\frac32+\frac{c_0a}4$ with $c_0\in\{1,2,3,4\}$, or $Q=2-\frac a3$, or $(a,Q)\in\{(\frac12,\frac85),(\frac12,\frac{17}{10}),(\frac13,\frac{23}{15})\}$. If $Q=2-\frac a3$, then $b=2-\frac43a\le\frac32$, so $r=2$. The last four cases are in degrees $30,80,110,140$; $30,66,96,168$; $30,72,102,156$; $20,72,92,176$, and they are not balanced: the weights
$w=(3,-4,-1,2)$, resp. $(1,0,1,-2)$ in the other three cases, have the sum $0$, $w\cdot m\ge0$ for all half and full types and $w\cdot m>0$ at the corner vertices, which contradicts (3.1). (The full types are, in the order $a,b,Q,P$: for $30,80,110,140$: $(0,0,2,1),(0,1,0,2),(1,0,3,0),(1,1,1,1),(2,1,2,0),(2,2,0,1),(3,2,1,0),(4,3,0,0),(12,0,0,0)$; for $30,66,96,168$: $(0,0,2,1),(0,4,1,0),(1,1,1,1),(1,5,0,0),(2,2,0,1),(12,0,0,0)$; for
$30,72,102,156$: $(0,0,2,1),(0,5,0,0),(1,1,1,1),(2,2,0,1),(12,0,0,0)$; for $20,72,92,176$ the same with $(18,0,0,0)$ instead of $(12,0,0,0)$. The half types contain only $a$.)
Let $Q=\frac32+\frac{c_0a}4$, $\nu=\frac a4=\frac1{4r}$; so $a=4\nu$, $b=\frac32+(c_0-4)\nu$, $Q=\frac32+c_0\nu$, $P=3-2c_0\nu$. For every vertex let $D=\frac23\tau-(l+j+2i)$; then $f:=4k+(c_0-4)l+c_0j-2c_0i=6rD$, $\sum f=0$, and $f=4r$ at the corner vertices; so there is a half or full vertex with $D<0$:
$$l+j+2i=\tfrac23\tau+|D|,\qquad(4-c_0)l+2c_0i=4k+c_0j+6r|D|\ge12|D|. \tag{3.13}$$
Half vertex: $i=0$: the left side is $\le3(2+|D|)<12|D|$. $i=1$: it is $\le(4-c_0)|D|+2c_0<12|D|$. Full vertex: $i=0$: it is $\le(4-c_0)(4+|D|)$, which is $<12|D|$ for $c_0\ge2$; for $c_0=1$ we need $12+3|D|\ge6r|D|$, so $r=2$, $|D|=1$, $l+j=5$ and $3l=4k+j+12$, i.e. $4l=4k+17$, no. $i=1$: it is $\le(4-c_0)(2+|D|)+2c_0=8+(4-c_0)|D|<12|D|$. $i=2$: it is $\le(4-c_0)|D|+4c_0$, so $4c_0\ge(6r-4+c_0)|D|$; hence $r=2$, $|D|=1$, $c_0\in\{3,4\}$; $c_0=4$ is
$Q=2$, excluded; $c_0=3$: $l+j=1$, $l=4k+3j$, no. $i\ge3$ is impossible. So $r\ge2$ is impossible.
*$r=1$.* $a=1$, $b=Q-1\in(\frac12,1)$, $P=4-2b$. With $y=l+j-2i$: $by=\tau-k-j-4i$, $\sum y=0$. The corner vertices are $k=1$. If always $y=0$, the types are $k=1,3,6$, $(2,2,0,1),(1,1,1,1),(0,0,2,1)$, and we get the same contradiction as in II.3 (now with the numbers of $P$, $b$, $Q$). So there is a vertex with $y<0$, hence $i\ge1$, and $b|y|=k+j+4i-\tau$, $|y|=2i-l-j$. $i=1$, half: $k+j+1=b|y|$, $|y|\le2$: for $|y|=2$, $k+1\in(1,2)$; for $|y|=1$, $k+j+1<1$; no. $i=1$, full:
$k+j-2=b|y|$: $|y|=2$: $k-2\in(1,2)$; $|y|=1$: $k+j-2\in(\frac12,1)$; no. $i=2$ (full): $k+j+2=b|y|$, $|y|=4-l-j$: $|y|=4$: $k+2\in(2,4)$, $k=1$, $b=\frac34$; $|y|=3$: $k+j+2\in(\frac32,3)$, $k=j=0$, $l=1$, $b=\frac23$; $|y|\le2$: $k+j+2<2$, no. $i\ge3$: $3P=12-6b>6$. So we get $\{45,60,105,150\}$ and $\{40,60,100,160\}$.

*II.5: $2P+c=6$, $c\in\{a,b\}$, $d$ the other one.* $P=3-\frac c2$, $Q=6-P-c-d=3-\frac c2-d>\frac32$, so
$$\tfrac c2+d<\tfrac32. \tag{3.14}$$
Let now $(k,l,j,i)$ be the numbers of $c,d,Q,P$. Then $(k-\frac{i+j}2)c+(l-j)d=\tau-3(i+j)$, and the sum of the left sides is $0$; the corner vertices contribute $1$ each. So there is a vertex with $3(i+j)>\tau$. A half vertex has at most one obtuse corner; so this is a full vertex with $i+j=3$. $3P\ge\frac{27}4>6$, and $2P+Q=6-c+Q>6$, so $i\le1$. If $i=1$: $kc+ld=6-P-2Q=\frac32c+2d-3$. The right side is not $0$ (case II.4) and it is $<\frac c2$ by (3.14). So $k=0$, and
$(2-l)d=3-\frac32c>0$, $l=1$, $d=3-\frac32c$, $\frac c2+d=3-c\ge\frac32$, a contradiction. So $j=3$, $i=0$, $(3-l)d=3-(\frac32-k)c$. The right side is $\ge\frac34$, so $l\le2$. $l=2$: $\frac c2+d\ge3-c\ge\frac32$, no. $l=1$: by (3.14) $3-(\frac32-k)c<3-c$, so $k=0$ and $\frac32c+2d=3$, i.e. $P+2Q=6$, excluded. $l=0$: $k\ge1$, since $k=0$ gives $Q=2$. Write $k_0$ for $k$. So
$$d=1+\tfrac{2k_0-3}6c,\qquad Q=2-\tfrac{k_0}3c,\qquad P=3-\tfrac c2,\qquad k_0c<\tfrac32. \tag{3.15}$$
The corner vertices contain only angles $c$: for $k_0\ge2$, $d>1$; for $k_0=1$, $d=1-\frac c6\geq\frac34$ and $1-d=\frac c6$ is not a multiple of $c$. So $c=\frac1r$. Let $u=\frac1{6r}$, so $c=6u$, $d=1+(2k_0-3)u$, $Q=2-2k_0u$, $P=3-3u$, and $2k_0<3r$. For the numbers $(k,l,j,i)$ at a vertex let $t=\tau-l-2j-3i$; then $f:=6k+(2k_0-3)l-2k_0j-3i=6rt$, $\sum f=0$ and $t=1$ at the corner vertices. So there is a half or full vertex with $t<0$:
$$l+2j+3i=\tau+|t|,\qquad2k_0j+3i=6k+(2k_0-3)l+6r|t|. \tag{3.16}$$
$k_0=1$: the two equations give $\tau+|t|=6k+6r|t|$, $(6r-1)|t|=\tau-6k\in\{3,6\}$, impossible. $k_0\ge2$ (so $r\ge2$): at a half vertex $i+j\le1$, and $2k_0<3r$, $3<6r$; no. At a full vertex $i+j\le3$. $j=3$, $i=0$: $l=|t|$ and $6k_0=6k+(2k_0-3)|t|+6r|t|$; $|t|=1$: $4k_0+3=6k+6r$, parity; $|t|\ge2$: $6k_0\ge4k_0-6+12r$, no. $j=2,i=1$: $l=|t|-1$ and $4k_0+3=6k+(2k_0-3)(|t|-1)+6r|t|$; $|t|=1$: parity; $|t|\ge2$: $4k_0+3\ge2k_0-3+12r$, no.
$j=2$, $i=0$: $l=2+|t|$ and $4k_0\ge3(2k_0-3)+6r$, no. $j=1$: $l\ge2$ and $2k_0+3i\ge l(2k_0-3)+6r$ with $i=1$, $l=1+|t|$ or $i=0$, $l=4+|t|$, no; $j=1,i=2$: $2P+Q>6$. $j=0$: $3i\ge6r$, $i\le2$, no. So II.5 gives nothing. $\square$

### 3.3 Pentagons

**Proposition 3.3.** Let $k=5$. Then the angles are $\{1,2,x,y,z\}$ with $x+y+z=6$ (family $\mathcal F_5$; in degrees $\{60,120,x,y,z\}$, $x+y+z=360$), or in degrees $\{30,90,120,135,165\}$ or $\{60,90,105,135,150\}$.

*Proof.* **Step 1.** Let $\mathcal T$ be the set of all types $T\in\mathbb Z_{\ge0}^5$ with $\sum T_j=3$ and $T\cdot\alpha=6$. By Lemma 1.1 more than $n$ vertices have a type in $\mathcal T$, and by (1.1) the sum of these types is $\le n(1,\dots,1)$. So the linear program
$$\max\sum_{T\in\mathcal T}z_T,\qquad z\ge0,\quad\sum_Tz_TT\le(1,1,1,1,1)$$
has a value $>1$. An optimal basic solution has a linearly independent support. Five independent types $T$ would determine $\alpha$ by $T\cdot\alpha=6$, so $\alpha=(2,\dots,2)$, whose sum is $10$ and not $9$. Hence there is a family of at most four independent types with value $>1$. The program `pentagon_angles.py` lists, up to the
names of the angles, all minimal families of this kind for which there is a vector $\alpha$ with $0<\alpha_j<3$, $\sum\alpha_j=9$, $\min\alpha_j\le1$ and $T\cdot\alpha=6$ on the family (exact rational arithmetic; the value of the linear program is computed by enumeration of the basic solutions). One of them, $\{3e_1,\,e_2+e_3+e_4\}$, gives $\mathcal F_5$; some others force the
angles $1$ and $2$ and are contained in $\mathcal F_5$; the remaining ones give one-parameter families $\alpha(t)$:

| | angles | $t$ |
|---|---|---|
| a | $2,\ 2,\ 1+t,\ 4-2t,\ t$ | $(\frac12,2)$ |
| b | $2,\ 2t,\ 4-2t,\ 3-t,\ t$ | $(\frac12,\frac32)$ |
| c | $2,\ \frac{4+2t}3,\ \frac{10-4t}3,\ \frac{7-t}3,\ t$ | $(\frac14,\frac52)$ |
| d | $2,\ 2+\frac t2,\ 2-t,\ 3-\frac t2,\ t$ | $(0,2)$ |
| e | $3-t,\ 2t,\ 2t,\ 6-4t,\ t$ | $(\frac34,\frac32)$ |
| f | $\frac{12-2t}5,\ \frac{6+4t}5,\ \frac{9+t}5,\ \frac{18-8t}5,\ t$ | $(\frac38,\frac94)$ |
| g | $3-t,\ 2t,\ \frac{3+t}2,\ \frac{9-5t}2,\ t$ | $(\frac35,\frac32)$ |
| h | $2+\frac t3,\ 2-\frac{2t}3,\ 2-\frac t6,\ 3-\frac t2,\ t$ | $(0,3)$ |
| i | $\frac{3+t}2,\ 3-t,\ 6-2t,\ \frac{3t-3}2,\ t$ | $(\frac32,3)$ |

**Step 2: at most $24$ pieces meet at a corner of $\Delta$.** Suppose that more than $24$ pieces meet there. Then some angle is $<\frac1{24}$. The angles are affine functions of $t$; their values at the ends of the parameter intervals are $0$ or $\ge\frac14$ (see the table; the program checks $\ge\frac1{24}$). So this angle tends to $0$ at one end. Let $s$ be the smallest of the angles that vanish at this end; $s<\frac1{24}$, and the
angles are $\alpha_j=A_j+B_js$ with $\sum B_j=0$. The program prints the eight cases that occur and checks: if $A_j=0$, then $B_j\ge1$; if $A_j>0$, then $A_j\ge\frac32$, $4A_j\in\mathbb Z$, $|B_j|\le\frac32$. For a type $m$ with $m\cdot\alpha=\tau$ we have $m\cdot A+s\,m\cdot B=\tau$. If $m\cdot A>\tau$, then $m\cdot A-\tau\ge\frac14$ and $m\cdot B\le-\frac1{4s}<-6$; but at a vertex there are
at most four angles with $A_j\ne0$, because these angles are $\ge\frac32-\frac1{16}>\frac65$, so $m\cdot B\ge-4\cdot\frac32=-6$. Hence $m\cdot A\le\tau$ and $m\cdot B\ge0$ for all types. At a corner vertex $m\cdot A=0$, since the angles with $A_j\ne0$ are $>1$, and so $m\cdot B=1/s>0$. This contradicts (3.1) with $w=B$.

**Step 3.** At a corner vertex at most two different corners of $Q$ occur (three angles $\le1$ would leave $\ge6$ for the other two, which are $<3$). For each family the program solves the equation $m\cdot\alpha(t)=1$ for all $m$ with at most two non-zero entries and $\sum m_j\le40$. This gives $365$ different sets of angles. For each of them it computes all half, full and corner types and looks for a rational vector $w$ with $w\cdot m\ge0$ for all half and
full types, $w\cdot m\ge1$ for all corner types and $\sum w_j\le0$, and verifies these inequalities exactly. Such a vector contradicts (1.1), because $\sum_vw\cdot m(v)=n\sum w_j$. It is found for all sets except $\{30,90,120,135,165\}$, $\{60,90,105,135,150\}$ and four sets that contain $60$ and $120$ and belong to $\mathcal F_5$. $\square$

Lemma 1.1 and Propositions 3.1–3.3 prove Claim 2. (As a test, the sets of angles that are multiples of $180/N$ degrees were checked by linear programming, for all $N\le120$ divisible by $3$ if $k=4$, for fifteen values $N\le60$ if $k=3$, and for thirteen values $N\le48$ if $k=5$: no other balanced sets were found.)

## 4. The sides of $\Delta$

From now on angles are in degrees again. Let $S$ be a side of $\Delta$ and consider the sides of pieces on $S$ in their order. The first one starts at a corner of $\Delta$, the last one ends at a corner of $\Delta$, and between two consecutive ones there is a half vertex. So only corners of $Q$ that occur at half vertices or at corners of $\Delta$ are end points of sides on $S$.

*(4.1) Corner rule. Suppose that the only corner types are single angles $60$. Then at a corner of $\Delta$ there is one piece with one corner of $60$, and both sides of the piece at this corner lie on $\partial\Delta$. So each of the two neighbours of this corner of $Q$ occurs at half vertices, or it is also an angle $60$ (if a side of the piece covers a whole side of $\Delta$, it ends at another corner of $\Delta$).*

**Lemma 4.1.** The angle sets $\{45,60,105,150\}$, $\{60,75,90,135\}$, $\{60,72,96,132\}$, $\{60,90,105,135,150\}$ do not occur for any $n$. For $\{40,60,100,160\}$ the cyclic order is $(60,40,160,100)$.

*Proof.* In all five cases $60$ occurs once in $Q$, and the only corner type is $\{60\}$. The half types are $\{45^4\},\{60^3\}$; $\{60^3\},\{90^2\}$; $\{60^3\}$; $\{60^3\},\{90^2\}$; $\{40^3,60\},\{60^3\},\{40^2,100\}$. By (4.1) both neighbours of $60$ are among $\{45\}$, $\{90\}$, $\emptyset$, $\{90\}$, $\{40,100\}$. $\square$

**Lemma 4.2.** Let $k=4$ with the angles $60,120,\theta,\theta'=180-\theta$, $0<\theta\le90$.
(a) If $\theta\notin\{30,60,80,90\}$, then at every vertex the angles $\theta$ and $\theta'$ occur equally often. If $\theta=80$, this holds at the half vertices.
(b) If $60$ and $120$ are neighbours (so that $Q$ is a trapezoid) and $\theta\notin\{30,60,90\}$, the dissection does not exist, for any $n$.

*Proof.* (a) Suppose that $\theta,\theta'$ occur $x$ and $x'>x$ times at a vertex; the other angles have the sum $60h$. Then $(x'-x)\theta=180x'+60h-\tau$, and $\theta<90$. $\tau=60$: the right side is $\ge120x'$, no. $\tau=180$: $x'\ge2$ is impossible ($\theta'>90$), and $x'=1$, $x=0$ gives $\theta=60h$, so $\theta=60$. $\tau=360$: $x'\le3$. $x'=1$: $\theta=60h-180$, $\theta=60$. $x'=2$: $x=0$: $\theta=30h$, $\theta\in\{30,60\}$; $x=1$:
$\theta=60h$, $\theta=60$. $x'=3$: $x=0$: $\theta=60+20h\in\{60,80\}$; $x=1$: $\theta\ge90$; $x=2$: $\theta\ge180$. So $x'\le x$ at all vertices if $\theta\notin\{30,60,80,90\}$, and at all half vertices if $\theta=80$. In the first case (3.1) gives $x=x'$. For $\theta=80$ the half types are $\{80,100\}$, $\{60,60,60\}$, $\{60,120\}$.
(b) The sides of $Q$ have the end angles $(60,120)$, $(120,\theta_1)$, $(\theta_1,\theta_2)$, $(\theta_2,60)$ with $\{\theta_1,\theta_2\}=\{\theta,\theta'\}$. By (a) a half vertex on $S$ that contains $\theta$ or $\theta'$ is of the type $\{\theta,\theta'\}$, and a corner of $\Delta$ contains neither of them ($\theta'\geq90$, and $\theta=80>60$ in the exceptional case). So on $S$ the ends $\theta_1$ and $\theta_2$ occur equally often. The side $(\theta_1,\theta_2)$ has one end of each kind, so the
sides $(120,\theta_1)$ and $(\theta_2,60)$ occur equally often on $S$, and therefore the ends $60$ and $120$ as well. But $S$ starts and ends with an end $60$, and at the half vertices $\{60,120\}$, $\{60,60,60\}$ there are at least as many ends $60$ as ends $120$. Contradiction. $\square$

**Lemma 4.3.** Let $k=5$. Then the cyclic order of the angles is one of the following:
(P1) $(120,60,60,y,z)$ with $y+z=300$, $120<y,z<180$; (P2) $(60,90,120,150,120)$; (P3) $(60,90,150,120,120)$; (P4) one of the four orders $(a,b,d,e,c)$, $(a,b,e,d,c)$, $(a,b,e,c,d)$, $(a,b,d,c,e)$ of $a,b,c,d,e=30,90,120,135,165$.

*Proof.* By Proposition 3.3 and Lemma 4.1 we have $\mathcal F_5$ or $\{30,90,120,135,165\}$.

*Family $\mathcal F_5$:* $60,120,x\le y\le z$, $x+y+z=360$. As $z<180$, $x+y>180$ and $y,z>90$.

(i) *None of $x,y,z$ is $60$ or $120$.* We claim that $x,y,z$ do not occur at half vertices and at corners of $\Delta$. A half vertex that contains $y$ has the remaining angle $180-y<x$, so it contains only $60,120$ besides $y$, and $y=120$; the same for $z$. So a half vertex or a corner of $\Delta$ can contain only $x$; suppose that this happens. At a half vertex $ix+60h=180$ with $i\ge1$, $h\in\{0,1,2\}$, so $x=\frac{60(3-h)}i$ and, since $x\le120$ and $x\ne60,120$,
$x\in\{\frac{180}i\ (i\ge2,i\neq3),\frac{120}i\ (i\ge3),\frac{60}i\ (i\ge2)\}$; at a corner of $\Delta$, $x=\frac{60}i$, $i\ge2$. In particular $x\le90$. Let $u$ be the number of $y$ and $z$ minus twice the number of $x$ at a vertex. By (3.1) $\sum u=0$, and there is a vertex with $u<0$; so there is a vertex with $u>0$, and it is a full vertex. Let $j,j',i$ be the numbers of $y,z,x$ there; $j+j'>2i$, $j+j'\le3$; the other angles have the sum $60h$.
$j+j'=1$: then $i=0$ and $y$ or $z=360-60h=120$, no. $j+j'=2$, $i=0$: $y+z=360-60h$ gives $x=60h$, no; $2y=360-60h$ or $2z=360-60h$ gives $y=150$ or $z=150$. $j+j'=3$, $i=1$: the sum is at least $(x+y)+2y>360$, no. $j+j'=3$, $i=0$: $3y=360-60h$ or $3z=360-60h$ gives $y=100$ or $z=100$; $2y+z=360-60h$ gives $y=x-60h\le x\leq90$, no; $y+2z=360-60h$ gives $z=x-60h$, no.
$z=100$: $x=260-y\ge160$, no. $y=100$: $z=260-x<180$, so $80<x\le90$, $x=90$, $z=170$; then a vertex with $z$ has the remaining angle $190$, which is only $90+100$; so each of the $n$ corners $z$ is at a vertex $\{x,y,z\}$, and no $x$ is left. No. $z=150$: $y=210-x\le150$, so $60<x\le90$, $x=90$, $y=120$, no. $y=150$: $z=210-x\ge150$ and $z<180$ give $30<x<60$, so $x\in\{45,40,36\}$, $z\in\{165,170,174\}$. A vertex with $z$ contains only one $z$ (the angle
$360-2z\le30$ is not a sum of angles, being $30,20,12$), and it contains an $x$: otherwise $360-z=150+x$ would be a multiple of $60$ or $150$ plus a multiple of $60$. So at every vertex the number of $z$ is at most the number of $x$, by (3.1) they are equal, and a half vertex or a corner of $\Delta$ does not contain $x$. This proves the claim.
Now the ends of the sides on $S$ are $60$ or $120$, and the only side of $Q$ with such ends is $(60,120)$, if it exists. So on $S$ there are as many ends $60$ as ends $120$, a contradiction as in Lemma 4.2(b).

(ii) *One of them is $120$:* angles $60,120,120,x,z$ with $x+z=240$, $60<x\le120\le z<180$. If $x=z=120$, or if $x\ne90$, then $x$ and $z$ do not occur at half vertices unless they are $120$ ($180-z<60$; $180-x$ is between $60$ and $120$ and is $60$ or $x$ only for $x=120$, $x=90$). The sides with both ends in $\{60,120\}$ are of the kind $(60,120)$ or $(120,120)$, since $60$ occurs once. So on $S$ there are at least as many ends $120$ as ends $60$, a contradiction as before. Let
$x=90$, $z=150$. The half types are $\{60^3\},\{60,120\},\{90,90\}$, so on $S$ the number of ends $60$ minus the number of ends $120$ is $\ge2$. A side contributes $1,0,-1,-2$ if its ends are $(60,90)$, $(60,120)$, $(90,120)$, $(120,120)$; so $60$ and $90$ are neighbours. By (4.1) $150$ is not a neighbour of $60$, so the other neighbour is $120$. This gives (P2) and (P3).

(iii) *One of them is $60$:* angles $60,60,120,y,z$, $y+z=300$, $y,z>120$; they do not occur at half vertices ($180-y<60$). By (4.1) one of the angles $60$ has its neighbours in $\{60,120\}$; this is (P1).

($60$ and $120$ cannot both occur among $x,y,z$, as $z<180$.)

*Angles $a,b,c,d,e=30,90,120,135,165$.* The only corner type is $\{a,a\}$, and the half types are $\{a^6\},\{a^3,b\},\{b,b\},\{a^2,c\}$. So $d,e$ occur only at full vertices; the types with $d$ or $e$ are $\{e,e,a\},\{e,d,a,a\},\{d,d,b\},\{d,d,a^3\}$. At a corner of $\Delta$ there are two pieces $T_1,T_2$ with the corner $a$; each of them has one side at $a$ on $\partial\Delta$ and the other one on the bisector. So one of the neighbours of $a$ is $b$ or $c$. On $S$ consecutive ends are
$(a,a),(a,b),(b,a),(b,b),(a,c),(c,a)$.
*If the neighbours of $a$ are $c$ and one of $d,e$:* the first side on $S$ starts with $a$ and ends with $c$; the next one must start with $a$, and it ends with $c$ again; so the last side does not end with $a$. Contradiction.
*Order $(a,b,c,d,e)$:* the sides $ab$ of $T_1,T_2$ are on $\partial\Delta$ and their sides $ea$ on the bisector; they end at the same vertex $v$ of type $\{e,e,a\}$. There a piece $T_3$ has its corner $a$ between the sides $de$ of $T_1$ and $T_2$. Its side $ea$ lies along one of them; since $d$ and $e$ do not occur at half vertices, $|ea|=|de|$. Its side $ab$ lies along the other one, and $|ab|\le|de|$, because $d$ does not occur at half vertices. But the projection of the closed polygon to
the direction of $ab$ gives $|ab|=\frac{\sqrt3}2|cd|+\cos15^\circ|de|+\frac{\sqrt3}2|ea|>|de|$, because $|ea|=|de|$ and $\cos15^\circ+\frac{\sqrt3}2>1$. Contradiction.
*Order $(a,b,c,e,d)$:* now $|ab|=\frac{\sqrt3}2|ce|+\cos15^\circ|ed|+\frac{\sqrt3}2|da|$ and $|da|=2|bc|+|ce|+2\sin15^\circ|ed|$; so $|ab|>(\cos15^\circ+\sqrt3\sin15^\circ)|ed|>|ed|$. The sides $da$ of $T_1,T_2$ on the bisector end at a vertex of type $\{d,d,b\}$ or $\{d,d,a^3\}$. In the first case a piece has its corner $b$ there, and its side $ab$ lies along a side $ed$ of $T_1$ or $T_2$; then $e$ is at a half vertex. In the second case the piece next to $T_1$
has its corner $a$ there, and along the side $ed$ of $T_1$ it has the side $ab$ (impossible, as before) or $da$, and then $|da|=|ed|$, because $d,e$ are not at half vertices. The same holds next to $T_2$. So the middle one of the three pieces lies between two sides $ab$, and its side $da$ lies along one of them; as $d$ is not at a half vertex, $|da|\ge|ab|>|ed|$. Contradiction.
The remaining orders, up to reflection, are those in (P4). $\square$

## 5. Triangular pieces

Here $k=3$, $n=p\ge5$ prime. (The result of this section is due to Beeson; the proof is independent.) The orientation of $Q$ does not matter; replace $Q$ by its mirror image if necessary, so that the angles have the counterclockwise order in which they are listed.

**Lemma 5.1.** Suppose that the angles of the triangle $Q$ are integer multiples of $180/M$ degrees and that $p$ does not divide $6M$. Then $n\ne p$.

*Proof.* Scale so that $s_j=2\sin\alpha_j$ (side $j$ opposite to the angle $\alpha_j$ in this proof only). Then $A(s)=s_1s_2s_3/\sqrt3$, so $\sqrt3L^2=p\,s_1s_2s_3$ with $L=\sum x_js_j$, $x_j\in\mathbb Z$. All numbers lie in the ring of integers of the cyclotomic field $\mathbb Q(\zeta_{12M})$, in which $p$ is unramified. Let $v$ be the valuation at a prime over $p$, $v(p)=1$. Up to a root of unity $s_j$ equals $1-\xi$ with
$\xi^M=1$, $\xi\ne1$, and $\prod_{\xi^M=1,\xi\ne1}(1-\xi)=M$; so $v(s_j)=0$. Also $v(3)=0$. The left side has an even valuation and the right side has valuation $1$. $\square$

**Proposition 5.2.** An equilateral triangle cannot be dissected into $p$ congruent triangles.

*Proof.* We use Proposition 3.1.

*(T0) $30,45,105$; $12,72,96$; $30,40,110$.* Lemma 5.1 with $M=12,15,18$ excludes all $p\ge5$ except $p=5$ in the second case. There the corners of $\Delta$ would be of the type $\{12^5\}$ and need $15>5$ angles $12$.

*(T1) $60,\beta,\gamma$ with $\beta+\gamma=120$, $\beta\le60$.* If $\beta=60$, then $L=xs_1$ and $L^2=ps_1^2$, so $p=x^2$. Let $\beta<60$. *Suppose first that $\beta$ and $\gamma$ occur equally often at every vertex.* Then for $Z=\pm1$ the numbers $c=(-1,Z,Z)$ for $(60,\beta,\gamma)$ form a multiplier: if $60$ occurs $h$ times and $\beta,\gamma$ occur $x$ times each, then
$h+2x\in\{1,3,6\}$ and $\prod c=(-1)^h$. Let $c',a,b$ be the sides $(60,\beta)$, $(\beta,\gamma)$, $(\gamma,60)$. Their values are $\eta=1,-Z,1$, so (2.3) says $N_Z(b+c'-Za)=3L$ for $Z=\pm1$. By the law of cosines $(b+c')^2-a^2=3bc'=3A(s)=3L^2/p$. Hence
$$N_1N_{-1}=3p . \tag{5.1}$$
Both factors are positive since $b+c'>a$, and $\le p$; so one of them is $p$. If $N_{-1}=p$, then all sides are positive in the sense of Lemma 2.2, which contradicts Lemma 2.2(i), as there is a wall. So $N_1=p$ and exactly the side $a$ is negative. By Lemma 2.2 the sides $a$ do not lie on $\partial\Delta$, and every wall contains exactly one side $a$ on one of its sides, and only sides $b,c'$ on the other. So
there are $p$ walls. Since $\beta<60<\gamma$, one of $b,c'$ is shorter than $a$ and the other one is longer; so $a$ is the sum of $m\ge2$ copies of the shorter one, on each of the $p$ walls. But there are only $p$ sides of this kind. Contradiction.
*Now suppose that $\beta,\gamma$ do not occur equally often at every vertex.* By (3.1) there is a vertex with $x$ angles $\beta$ and $x'>x$ angles $\gamma$, and $(x'-x)\beta=120x'+60h-\tau$, $\beta<60$. $\tau=60$ is impossible; $\tau=180$: $x'=2$, $x=0$, $\beta=30$ ($x'=1$ gives $\beta=60(h-1)$, $x'=2,x=1$ gives $\beta\geq60$, and $x'\ge3$ is impossible because $\gamma>60$); $\tau=360$: $x'=1$: $\beta$ would be a multiple of $60$; $x'=2$: $\beta=30$; $x'=3$: $(3-x)\beta=60h$, $\beta\in\{20,40,30\}$; $x'=4$:
$(4-x)\beta=120+60h$, $\beta\in\{30,45,40\}$; $x'=5$: $(5-x)\beta=240+60h$, $x=0$, $\beta=48$; $x'\ge6$ is impossible. The angles are multiples of $180/M$ with $M=9,6,12,15$ for $\beta\in\{20,40\},30,45,48$, so Lemma 5.1 leaves only $\beta=48$, $p=5$. In this case the vertex has the type $\{72^5\}$ and contains all angles $72$. The remaining vertices contain only $60$ and $48$, and those with an angle $48$ are of the type $\{48^5,60^2\}$. So
$F\ge2$ and $H=n-1-2F\le0$ (Lemma 1.1), there are no half vertices, and each side of $\Delta$ is one side of a piece. The piece at a corner of $\Delta$ (the corner types are $\{60\}$) has two sides of length $L$ and the angle $60$ between them; it is $\Delta$. Contradiction.

*(T2) $120,\alpha,\beta$ with $\alpha+\beta=60$, $\alpha\le30$.* If $\alpha=30$, the sides are $1,1,\sqrt3$ up to scaling, $A(s)=1$, $L=x+x'\sqrt3$ with $x,x'\in\mathbb Z_{\geq0}$ and $L^2=p$; so $xx'=0$ and $p=x^2$ or $p=3x'^2$, impossible. Let $\alpha<30$. *Suppose that $\alpha,\beta$ occur equally often at every vertex.* Then $c=(1,Z,-Z)$ for $(120,\alpha,\beta)$ is a multiplier for $Z=\pm1$: with $h$ angles $120$ and $x$ angles
$\alpha$ and $\beta$, $2h+x\in\{1,3,6\}$, $\prod c=(-1)^x$. Let $b,c',a$ be the sides $(120,\alpha)$, $(\alpha,\beta)$, $(\beta,120)$. The values are $\eta=1,-Z,-1$ and $N_Z(b-a-Zc')=3L$. Since $c'^2=a^2+ab+b^2$, $(b-a)^2-c'^2=-3ab=-3A(s)$, so $N_1N_{-1}=-3p$. Hence $|N_Z|=p$ for one $Z$. As $|b-a|<c'$, $N_1<0<N_{-1}$. If $N_{-1}=p$, then $\kappa=1$ and the signs of $b,c',a$ are $+,+,-$; if $N_1=-p$, then $\kappa=-1$
and they are $-,+,+$. In both cases exactly one of $a,b$ is negative and lies alone on one side of a wall, and there are $p$ walls of this kind (all walls). The other side of the wall consists of sides $c'$ and of the other one of $a,b$; $c'$ is the longest side. So the negative one is a sum of copies of the other one, on each of $p$ walls. Since there are only $p$ copies, it is one copy each time, $a=b$, $\alpha=30$. Contradiction.
*Otherwise* there is a vertex with $x$ angles $\alpha$ and $x'>x$ angles $\beta$ and $h$ angles $120$: $(x'-x)\alpha=60x'+120h-\tau$, $\alpha<30$. $\tau=60$, or $\tau=180$ and $h=1$: $(x'-x)\alpha=60(x'-1)$, but the left side is positive and $<30x'$, no. $\tau=180$, $h=0$: $(x'-x)\alpha=60(x'-3)$ and $x'(60-\alpha)\le180$, so $x'\in\{4,5\}$; this gives $\alpha=15$ ($x'=4,x=0$), $20$ ($x'=4,x=1$), $24$ ($x'=5,x=0$). $\tau=360$: $(x'-x)\alpha=60(x'-6+2h)$ and
$x'(60-\alpha)\le360-120h$, so $x'<12-4h$; the solutions with $0<\alpha<30$ are $\alpha=\frac{60}7,10,12,15,20$ ($x'=7$, $h=0$), $15,\frac{120}7,20,24$ ($x'=8$), $20,\frac{45}2,\frac{180}7$ ($x'=9$), $24,\frac{80}3$ ($x'=10$), $\frac{300}{11}$ ($x'=11$), all with $h=0$; $12,15,20$ ($x'=5$), $20,24$ ($x'=6$), $\frac{180}7$ ($x'=7$) with $h=1$; $20$ ($x'=3$) with $h=2$. All angles are multiples of $180/M$ with $M=21,18,15,12,9,24,27,33$, and Lemma 5.1 leaves
$p=5$, $\alpha\in\{12,24\}$; $p=7$, $\alpha\in\{\frac{60}7,\frac{120}7,\frac{180}7\}$; $p=11$, $\alpha=\frac{300}{11}$. Since $x'\le p$, the vertex above is $(x',x,h)=(5,0,1)$, $\tau=360$, for $\alpha=12$; $(5,0,0)$, $\tau=180$, for $\alpha=24$; $(7,0,0)$, $(7,0,1)$, $\tau=360$, for $\alpha=\frac{60}7,\frac{180}7$; $(11,0,0)$, $\tau=360$, for $\alpha=\frac{300}{11}$. For $\alpha=\frac{120}7$ the only possibility is $x'=8>p$, so this value does not occur. In the other cases the vertex contains all $p$ angles $\beta$. So the corners of $\Delta$ contain only angles $\alpha$, and need
$3\cdot60/\alpha$ of them: $15>5$ for $\alpha=12$, $21>7$ for $\alpha=\frac{60}7$, and $60/\alpha$ is not an integer for the others. Contradiction. $\square$

## 6. Quadrilaterals with the angles $60,120,\theta,180-\theta$

Here $k=4$, $n=p\ge5$ prime, $\theta'=180-\theta$ and $0<\theta\le90$. If $60$ and $120$ are opposite corners, the cyclic order is $(60,\theta,120,\theta')$: *cyclic type*. If they are neighbours, $Q$ is a trapezoid (or a parallelogram). By Lemma 4.2(b) trapezoids have $\theta\in\{30,60,90\}$.

**6.1 $\theta=60$.** *Parallelogram* $(60,120,60,120)$: use $u\mapsto u^3$, i.e. $c=(-1,1,-1,1)$. Then $\eta=(1,-1,-1,1)$ and $\ell(s)=s_1-s_2-s_3+s_4=0$, which contradicts (2.3).

*Trapezoid* $(60,60,120,120)$: $c=(-1,-1,1,1)$, $\eta=(1,1,-1,1)$. The sides are the long base $s_1$, a leg $\lambda=s_2=s_4$ and the short base $s_3=s_1-\lambda$. So $\ell(s)=3\lambda$ and $L=N\lambda$, $1\le N\le p$. The area is $A(s)=\lambda(s_1+s_3)=\lambda(2s_3+\lambda)$, so $N^2\lambda=p(2s_3+\lambda)$.

(a) $p\nmid N$. Scale so that $\lambda=2p$; then $s_3=N^2-p$. On a side $S$ of $\Delta$ let $x$ be the number of (long and short) bases and $x'$ the number of long bases and legs: $L=2pN=2px'+(N^2-p)x$. So $p\mid x$. Since a piece has at most one side on $S$, $x\in\{0,p\}$. At a corner of $\Delta$ there is one piece with an angle $60$, and one of its two sides on $\partial\Delta$ there is a long base. So $x=p$ for some
side $S$: every piece has a base on $S$. At the corner of $\Delta$ opposite to $S$ a piece has its long base on another side $S'$ of $\Delta$, so also every piece has a base on $S'$. But the bases of a piece are parallel, and $S,S'$ are not. Contradiction.

(b) $p\mid N$, so $N=p$, and Lemma 2.2 applies with $\kappa=1$. Only the side $3$ is negative; $\mu=0$ at the angles $60$ and $\mu=1$ at the angles $120$. So the full vertices are of the type $\{120,120,120\}$, and all half vertices are of the type $\{60,120\}$ (exactly one corner with $\mu=0$). The excess is $E=0$ and $F=1$ by Lemma 1.1. Every wall contains exactly one short base, alone on its side of the wall. The full vertex
contains $3$ of the $2p$ angles $120$. Since $p>3$, there is a piece $T$ both of whose angles $120$ are at half vertices $\{60,120\}$. Let $W$ be the wall with the short base of $T$; the ends of the short base are the two corners $120$ of $T$, and the corners on the other side of $W$ at the ends of $W$ are angles $60$. (At the half vertex the sides along the boundary line are positive, so the short base of $T$ lies on the ray between the two
corners.) The other side of $W$ consists of long bases $(60,60)$ and legs $(60,120)$; between two consecutive ones there is a half vertex $\{60,120\}$. Counting ends, (number of ends $60$) $=$ (number of ends $120$) $+2$, so there is exactly one long base. So $s_3\ge s_1$. Contradiction.

**6.2 Cyclic type, $\theta\notin\{30,60,80,90\}$.** Let the sides $a,b,c,d$ have the ends $(60,\theta)$, $(\theta,120)$, $(120,\theta')$, $(\theta',60)$. We need the following facts, valid for all $\theta\in(0,180)$. The directions are $1$, $-z^{-1}$, $-\zeta z^{-1}$, $-\zeta$ with $z=e^{i\theta}$. Multiply the equation $a-bz^{-1}-c\zeta z^{-1}-d\zeta=0$ by $e^{i(\theta/2-30^\circ)}$ and take the imaginary part:
$$(a+c)\,\sin(30^\circ-\tfrac\theta2)=(b-d)\,\sin(30^\circ+\tfrac\theta2). \tag{6.1}$$
The area is $A(s)=ad+bc$, and both triangles over the diagonal between $\theta$ and $\theta'$ give $a^2+d^2-ad=b^2+c^2+bc$, that is
$$3A(s)=\mathsf T^2-\mathsf q^2,\qquad\mathsf T=a+d,\quad\mathsf q=b-c. \tag{6.2}$$
By Lemma 4.2(a) $\theta,\theta'$ occur equally often, say $x$ times, at every vertex; with $h$ angles $60$ and $h'$ angles $120$ we have $h+2h'+3x\in\{1,3,6\}$. So $c=(-1,Z,1,-Z)$ is a multiplier for $Z=\pm1$: the product in (M1) is $(-1)^{h+x}$, the product in (M0) is $Z^2=1$. Here $\eta=(1,-Z,Z,1)$, so (2.3) says $N_Z(\mathsf T-Z\mathsf q)=3L$. Multiply for $Z=1$ and $Z=-1$ and use $\mathsf T^2-\mathsf q^2=3A(s)=3L^2/p$:
$$N_1N_{-1}=3p.$$
As $\mathsf T>|\mathsf q|$, both factors are positive, and they are $\le p$. So $N_Z=p$ for one $Z$. If we replace $Q$ by its mirror image, then $\theta$ and $\theta'$, $b$ and $c$, $a$ and $d$, and $Z$ and $-Z$ are exchanged, and the numbers $\kappa_T$ do not change, because $\eta_a=\eta_d=1$. So we may assume that $N_1=p$ (we do not use $\theta<90$ any more). By Lemma 2.2 the side $b$ is negative and $a,c,d$ are positive; $\mu=0,1,1,0$ at $60,\theta,120,\theta'$. At a full vertex only $\theta$ and $120$ can occur, and $\theta,\theta'$ occur
equally often; so full vertices are $\{120,120,120\}$. At a half vertex exactly one corner has $\mu=0$; so the half types are $\{60,120\}$ and $\{\theta,\theta'\}$, and the corner type is $\{60\}$. Again $E=0$, $F=1$, and since $p>3$ there is a piece $T$ whose angle $120$ is at a half vertex $\{60,120\}$. Its side $b$ is alone on one side of a wall $W$. The end $\theta$ of this side lies at a vertex $\{\theta,\theta'\}$, the only type that contains $\theta$. The sides along the boundary line at a half vertex are positive, so at both ends of the side $b$ of $T$ the wall $W$ ends, and the
corner on the other side of $W$ is $60$ at the end $120$ of $b$ and $\theta'$ at the end $\theta$. The other side of $W$ consists of sides $a,c,d$, and between consecutive ones there is a half vertex $\{60,120\}$ or $\{\theta,\theta'\}$. If they occur $x_a,x_c,x_d$ times, then counting the ends gives $x_a+x_d=x_c+1$ (ends $60$ and $120$) and $x_c+x_d=x_a+1$ (ends $\theta'$ and $\theta$). So $x_d=1$, $x_a=x_c=:m$ and
$$b-d=m(a+c).$$
$m=0$ contradicts (6.1), because $\theta\ne60$ and $a+c>0$. If $m\ge1$, then $b-d\ge a+c>0$, so $\sin(30^\circ-\frac\theta2)>0$ by (6.1), $\theta<60$, and then $\sin(30^\circ-\frac\theta2)<\sin(30^\circ+\frac\theta2)$ gives $a+c>b-d$. Contradiction.

**6.3 $\theta\in\{30,90\}$.** All angles are multiples of $30$ and $p$ is odd, so Lemma 2.3 applies.

*Trapezoids $(60,90,90,120)$ and $(60,30,150,120)$.* With $l$ the leg $(120,60)$ and $x$ the short base, the sides are $(x+\frac l2,\frac{\sqrt3}2l,x,l)$ and $(x+2l,\sqrt3l,x,l)$, and $\ell(s)=\frac32l-i\frac{\sqrt3}2l$ and $3l+i\sqrt3l$. This contradicts Lemma 2.3.

*Trapezoid $(60,150,30,120)$.* The sides are $(x,\sqrt3l,x+l,l)$, $\ell(s)=i\sqrt3l$ and $A(s)=(2x+l)l$. By (2.4) $L=Nl/\sqrt3$ with $N=-a_4\in\mathbb Z$, $0<N\le p$ (because $|a_4|\le|\mathrm{Im}P|+|\mathrm{Im}R|\le p$). So $N^2l=3p(2x+l)$ and $x/l\in\mathbb Q$; let $x,l$ be coprime integers.
If $p\nmid N$, then $p\mid l$. The relation (1.2) splits into $\Delta_2=0$ and $x(\Delta_1+\Delta_3)=-l(\Delta_3+\Delta_4)$; so $l\mid\Delta_1+\Delta_3$, and by (1.3) $\Delta_1+\Delta_3=0$, $\Delta_3+\Delta_4=0$ for all walls. These relations hold for all $(x,l)$, so $\mathcal C\subset\mathcal V$, which contradicts Lemma 1.2 ($\dim\mathcal C=2$).
If $p\mid N$, then $N=p$. The sum of the numbers $\mathrm{Re}(\kappa_Ti)$ over the direct and $\mathrm{Re}(-\kappa_Ti)$ over the reflected pieces is $-a_4=p$, so each of them is $1$; that is, $\chi_T(2)=1$ for all pieces $T$, and then $\chi_T(1),\chi_T(3),\chi_T(4)\in\{\pm i\}$. A wall with a side $2$ on one side would need sides with the value $-1$ on the other side; there are none. So all $p$ sides $2$ lie on $\partial\Delta$, and $\partial\Delta$ contains no other sides, as they have the value $1$.
Hence each side of $\Delta$ consists of the same number $m$ of sides $2$, and $p=3m$. Contradiction.

*Cyclic type $\theta=90$, $(60,90,120,90)$.* $\ell(s)=\mathsf T-i\mathsf q$. The solutions of the closing equations with $\mathsf q/\mathsf T\in\mathbb Q$ are, up to a common factor,
$$(a,b,c,d)=(\sqrt3x-y,\;x+\sqrt3y,\;x-\sqrt3y,\;\sqrt3x+y),\qquad\ell(s)=2\sqrt3(x-iy),\quad A(s)=4(x^2-y^2),$$
with coprime integers $x>\sqrt3|y|$. (Indeed $c=\frac{\sqrt3}2a-\frac b2$, $d=\frac a2+\frac{\sqrt3}2b$, so $\mathsf T=\frac12(3a+\sqrt3b)$, $\mathsf q=\frac12(3b-\sqrt3a)$, and $\mathsf q/\mathsf T=y/x$ gives $a:b=(\sqrt3x-y):(x+\sqrt3y)$.) By (2.4) $3L=2\sqrt3\lambda$ with $\lambda=a_1x+a_4y\in\mathbb Z$ (here $\ell_2=-2\sqrt3y$), so $L^2=pA(s)$ gives $\lambda^2=3p(x^2-y^2)$. If $y=0$, then $x=1$ and $\lambda^2=3p$, impossible for $p\ne3$.
So $y\ne0$, and $p\mid x^2-y^2\ne0$, hence $p\le x+|y|$. Let $\Delta$ be the relation (1.2) of a wall, with the components $\Delta_a,\dots,\Delta_d$. It splits into
$$x(\Delta_a+\Delta_d)+y(\Delta_b-\Delta_c)=0,\qquad x(\Delta_b+\Delta_c)-y(\Delta_a-\Delta_d)=0,$$
so $\Delta_a+\Delta_d=yj_2$, $\Delta_b-\Delta_c=-xj_2$, $\Delta_a-\Delta_d=xj_1$, $\Delta_b+\Delta_c=yj_1$ with integers $j_1,j_2$. Suppose $(j_1,j_2)\ne(0,0)$. Since $xj_1+yj_2$ and $yj_1-xj_2$ are even and $x,y$ are coprime, $j_1,j_2$ are both even, or $x,y,j_1,j_2$ are all odd. We have $|\Delta_a|+|\Delta_d|=\max(|yj_2|,|xj_1|)$ and $|\Delta_b|+|\Delta_c|=\max(|xj_2|,|yj_1|)$. In the first case the sum is $\ge2(x+|y|)\ge2p$, in the second case it is $\ge2x>x+|y|\ge p$.
Both contradict (1.3). So all relations are trivial, $\mathcal V=\mathbb R^4$, and Lemma 1.2 is violated.

*Cyclic type $\theta=30$, $(60,30,120,150)$.* The closing equations are $b-c=\sqrt3d$ and $a=\sqrt3b-d$, so $\mathsf T=\sqrt3b$, $\mathsf q=\sqrt3d$, and $\ell(s)=\mathsf T+i\mathsf q$. So $d/b\in\mathbb Q$, and up to a common factor
$$(a,b,c,d)=(\sqrt3x-y,\;x,\;x-\sqrt3y,\;y),\qquad A(s)=x^2-y^2,$$
with coprime positive integers $x,y$, $x>\sqrt3y$. By (2.4) $3L=\sqrt3\lambda$, $\lambda\in\mathbb Z$, so $\lambda^2=3p(x^2-y^2)$, and $p\mid x^2-y^2$, $p\le x+y$. The relation of a wall splits into $x\Delta_a=y\Delta_c$ and $x(\Delta_b+\Delta_c)=y(\Delta_a-\Delta_d)$, so $\Delta_a=yj_1$, $\Delta_c=xj_1$, $\Delta_b=yj_2-xj_1$, $\Delta_d=yj_1-xj_2$. If $j_1\ne0$, then $|\Delta_a|+|\Delta_c|\ge x+y\ge p$, and $\Delta_b,\Delta_d$ are not both $0$ because $x\ne y$; this
contradicts (1.3). If $j_1=0$, $j_2\ne0$, then $|\Delta_b|+|\Delta_d|=(x+y)|j_2|\ge p$, so by (1.3) $|j_2|=1$, $x+y=p$, all pieces have a side on the wall, and one side of the wall consists of exactly $x\ge2$ sides $d$. At the half vertex between two of them the ends of the sides $d$ have the angles $150$ or $60$ and a sum $\le180$; so both are $60$, and a third piece with an angle $\le60$ has a corner there; it has no side on the wall. Contradiction. So all
relations are trivial, which contradicts Lemma 1.2.

**6.4 Cyclic type, $\theta=80$.** All angles are multiples of $20$, and $e^{i20^\circ m}\mapsto(-1)^m$ is a homomorphism as in Example A, with $c=(-1,1,1,-1)$ for $(60,80,120,100)$. So $\eta=(1,-1,1,1)$ and $N(\mathsf T-\mathsf q)=3L$. With (6.2), $N^2(\mathsf T-\mathsf q)=3p(\mathsf T+\mathsf q)$. So $\mathsf q/\mathsf T\in\mathbb Q$; let $\mathsf T=x$, $\mathsf q=y$ be coprime integers, $x>|y|$. If $p\nmid N$, then $p\mid x-y$; if $p\mid N$, then $p^2\mid N^2$ and $p\mid x+y$. So $y\ne0$ and
$p\le x+|y|$. Let $f=x-y$, $g=x+y$ and $\sigma=\sqrt3\tan40^\circ$. The closing equations and $\mathsf T-\mathsf q=f$, $\mathsf T+\mathsf q=g$ give
$$4a=\tfrac f\sigma+f+g-\tfrac{g\sigma}3,\quad4b=\tfrac f\sigma-f+g+\tfrac{g\sigma}3,\quad4c=\tfrac f\sigma+f-g+\tfrac{g\sigma}3,\quad4d=-\tfrac f\sigma+f+g+\tfrac{g\sigma}3 .$$
$\sigma$ is a zero of the irreducible polynomial $X^3+9X^2-9X-9$, so $1,\sigma,\sigma^{-1}$ are linearly independent over $\mathbb Q$. The relation of a wall splits into $\Delta_a+\Delta_b+\Delta_c-\Delta_d=0$, $-\Delta_a+\Delta_b+\Delta_c+\Delta_d=0$ and $f(\Delta_a-\Delta_b+\Delta_c+\Delta_d)+g(\Delta_a+\Delta_b-\Delta_c+\Delta_d)=0$. So $\Delta_a=\Delta_d$, $\Delta_c=-\Delta_b$ and $x\Delta_a+y\Delta_b=0$, hence $\Delta_a=\Delta_d=yj$, $\Delta_b=-\Delta_c=-xj$. If
$j\ne0$, then $\sum|\Delta_j|\ge2(x+|y|)\ge2p$, which contradicts (1.3). So all relations are trivial, which contradicts Lemma 1.2.

(All formulas of 6.2–6.4 are checked symbolically by `check_forms.py`. The parametrisations are complete, because they are linear and injective and $\dim\mathcal C=2$. *Remark:* in 6.3 and 6.4 one can avoid Minkowski's inequality: if all relations are trivial, then the first part of the proof of Lemma 1.2 shows that $pA$ is the square of a linear form on the plane $\mathcal C$; but $A$ is $(2x+l)l$, $4(x^2-y^2)$, $x^2-y^2$, $\frac13(x^2-y^2)$ there with real $x,y$, resp. $x,l$.)

## 7. The other quadrilaterals

$n=p\ge5$ prime. By Proposition 3.2 and Lemma 4.1 the sets $\{30,90,120,120\}$, $\{60,60,90,150\}$, $\{20,80,120,140\}$, $\{40,60,100,160\}$ (order $(60,40,160,100)$), $\{15,90,120,135\}$, $\{30,45,120,165\}$ remain.

**7.1 $\{30,90,120,120\}$ and $\{60,60,90,150\}$.** We show that $n$ is not odd. By Lemma 2.3 $\ell_1,\ell_2$ are linearly dependent over $\mathbb Q$. For the four cyclic orders the closed quadrilaterals with this property are, up to a common factor, with $g,h$ (or $x,y$, or $x,w$) positive and rational:

| order | $s$ | $\ell(s)$ | $A(s)$ |
|---|---|---|---|
| $(30,90,120,120)$ | $(3g,\,h,\,\sqrt3g-h,\,\sqrt3g+h)$ | $3g-3ih$ | $3g^2-h^2+2\sqrt3gh$ |
| $(30,120,90,120)$ | $(x+\sqrt3y,\,x,\,y,\,y+\sqrt3x)$ | $\sqrt3(y-ix)$ | $x^2+y^2+2\sqrt3xy$ |
| $(60,60,90,150)$ | $(x+\sqrt3w,\,x,\,3w,\,x-\sqrt3w)$ | $3x-3iw$ | $x^2-3w^2+2\sqrt3xw$ |
| $(60,90,60,150)$ | $(g,\,h,\,\sqrt3g-h,\,\sqrt3h-g)$ | $\sqrt3(h-ig)$ | $2\sqrt3gh-g^2-h^2$ |

(General solutions of the closing equations: $(\sqrt3(x+y),x,y,2x+y)$ with $\ell=\sqrt3(x+y)-3ix$; the second line with real $x,y$; $(2x-y,x,\sqrt3(x-y),y)$ with $\ell=3x-i\sqrt3(x-y)$; the fourth line with real $g,h$.) By (2.4) $3L$ is a combination of $\ell_1,\ell_2$ with integer coefficients, so $L^2\in\mathbb Q$. But $L^2=nA(s)$ is irrational. Contradiction.

**7.2 Reduction modulo $p$.** We now use $K=\mathbb Q(\cos20^\circ)$ if all angles are multiples of $20$ and $K=\mathbb Q(\sqrt2,\sqrt3)$ if all angles are multiples of $15$. In the first case we divide the imaginary part of the closing equation by $\sin60^\circ$; the numbers $\cos20^\circ m$ and $\sin20^\circ m/\sin60^\circ$ lie in $K$. So Lemma 1.3 applies. In both cases $p\ge5$ is unramified in $K$ (the discriminants are $81$ and $2304$),
the coefficients of the closing equations and of the quadratic form $A$ are integral at the primes over $p$, and $\sin15^\circ m$, $\sin20^\circ m/\sin60^\circ$ are $0$ or units there. For the space of closed polygons we use the basis of the program, in which the sides $3,\dots,k$ are the free coordinates; its denominators contain only the primes $2,3$ (checked by the program), and since the sine of the direction of side $2$ is a unit at $\mathfrak p$, the reduction of this basis is a basis of the space of closed polygons modulo $\mathfrak p$.

**Lemma 7.1.** Let $n=p$, let $\mathfrak p$ be a prime of $K$ over $p$ and $\mathbb F$ its residue field. There is $\bar s\in\mathbb F^k$, $\bar s\ne0$, that satisfies the closing equations, $A(\bar s)=0$, the relations (1.2) of all walls and $\sum_jx_j(S)\bar s_j=0$ for all sides $S$ of $\Delta$; and for every multiplier as in Example A with values in the $M$-th roots of unity,
$P\ell(\bar s)+R\bar\ell(\bar s)=0$ in $\mathbb F\otimes\mathbb Z[\zeta_M]$, where $\ell(\bar s)=\sum\bar s_j\otimes\eta_j$, $\bar\ell(\bar s)=\sum\bar s_j\otimes\bar\eta_j$.

*Proof.* Scale so that $L=1$; then $s\in K^k$ by Lemma 1.3, and $pA(s)=1$. Let $v$ be the valuation of $\mathfrak p$, $v(p)=1$, and $f=-\min_jv(s_j)$. Since $v(A(s))=-1\ge-2f$, $f\ge1$. Let $\tilde s=p^fs$ and let $\bar s$ be its reduction; $\bar s\ne0$. Then $v(A(\tilde s))=2f-1>0$ and $p^fL$ reduces to $0$. The closing equations, (1.2) and $L=\sum x_js_j$ are linear and hold for $\tilde s$ (with $p^fL$ in place of $L$). Finally, (2.1) is an identity in $\mathbb Z[\zeta_M]$; the left side is $P\eta_j+R\bar\eta_j$. Tensor it with $\bar s_j$ and add over $j$: the right side is $\sum_W\chi(W)\sum_j\Delta_j(W)\bar s_j+\sum_jb_j\bar s_j=0$. $\square$

*$\{20,80,120,140\}$ and $(60,40,160,100)$.* Use $c$ with $e^{i20^\circ m}\mapsto(-1)^m$; so $N\ell(\bar s)=0$ in $\mathbb F$ for every $\mathfrak p\mid p$. Suppose $p\nmid N$. Then $\ell(\bar s)=0$. The closed quadrilaterals form a plane; if $q_0,q_1$ is the basis used in the program, the zero of $\ell$ is spanned by $v_0=\ell(q_1)q_0-\ell(q_0)q_1$, and $A(v_0)=0$ in $\mathbb F$. (If $\ell(q_0)=\ell(q_1)=0$ in $\mathbb F$ this is trivial.) So every $\mathfrak p$ over $p$
divides the number $A(v_0)\in K$. But the norm of $A(v_0)$ is $\pm72$ or $\pm8$ in the four cases (`sporadic.py`). So $p\mid N$ and $N=\pm p$, and Lemma 2.2 applies.
For $\{20,80,120,140\}$ the corners of $\Delta$ have the type $\{20,20,20\}$, and Lemma 2.2(ii) gives $3\mu=2$ for the number $\mu$ of the angle $20$. Contradiction.
For $(60,40,160,100)$ the sides are $(60,40),(40,160),(160,100),(100,60)$ with $\eta=(1,-1,1,1)$. If $\kappa=-1$, the only positive side is $(40,160)$; but the sides on $\partial\Delta$ are positive, and $160$ does not occur at half vertices. So $\kappa=1$, only $(40,160)$ is negative, and $\mu=0,1,1,0$ at $60,40,160,100$. By Lemma 2.2(iii) $100$ does not occur at full vertices, and at a half vertex exactly one of the angles is $60$ or $100$; so each of the $p$ angles $100$ is at a
half vertex of the type $\{40,40,100\}$, and we would need $2p$ angles $40$. Contradiction.

**7.3 $\{15,90,120,135\}$ and $\{30,45,120,165\}$.** Use the homomorphism $e^{i15^\circ m}\mapsto\zeta_8^m$, $\zeta_8=e^{i\pi/4}$ (indeed $\zeta\mapsto\zeta_8^4=-1$). So $P,R\in\mathbb Z[\zeta_8]$.

**Lemma 7.2.** For each of the six cyclic orders and every prime $p\ge5$: $P\equiv R\equiv0\pmod p$ in $\mathbb Z[\zeta_8]$.

*Proof.* Let $q_0,q_1\in K^4$ be the basis of the closed quadrilaterals described in 7.2, and let $M(v)=P\ell(v)+R\bar\ell(v)$. By Lemma 7.1, for every $\mathfrak p\mid p$ there is a non-zero $\bar s=t_0q_0+t_1q_1$ with $A(\bar s)=0$ and $t_0M(q_0)+t_1M(q_1)=0$ in $\mathbb F\otimes\mathbb Z[\zeta_8]$. Hence the vector $M(q_1)q_0-M(q_0)q_1$ is a multiple of $\bar s$ in $(\mathbb F\otimes\mathbb Z[\zeta_8])^4$, and
$$G(P,R):=A\big(M(q_1)q_0-M(q_0)q_1\big)=0\quad\text{in }\mathbb F\otimes\mathbb Z[\zeta_8].$$
$G$ is a quadratic form in $P,R$ with coefficients in $K\otimes\mathbb Q(\zeta_8)$. Write $G=G_1+\sqrt2G_2+\sqrt3G_3+\sqrt6G_6$ with quadratic forms $G_i$ over $\mathbb Q(\zeta_8)$ (the denominators are products of powers of $2$ and $3$). The numbers $1,\sqrt2,\sqrt3,\sqrt6$ have the discriminant $9216=2^{10}3^2$, so they form a basis of the $p$-integral elements of $K$. Since $G(P,R)$ vanishes at all primes of $K$ over $p$ and $p$ is unramified, $G_i(P,R)\equiv0\pmod p$ for all four $i$. Now $\mathbb Z[\zeta_8]/p$ is a product of fields. Let $\mathbb E$ be one of them. If the image of $(P,R)$ in $\mathbb E^2$ were not zero, then all
resultants $\mathrm{Res}(G_i,G_j)\in\mathbb Q(\zeta_8)$ would vanish in $\mathbb E$, and $p$ would divide the numerators of their norms. The program `sporadic.py` computes these norms exactly; for each of the six orders at least one of them is $\pm2^\alpha3^\beta$ with integers $\alpha,\beta$. So $(P,R)$ is zero in all $\mathbb E$. $\square$

Write $P=\sum_{j=0}^3P_j\zeta_8^j$, $R=\sum R_j\zeta_8^j$. Since the $\kappa_T$ are eighth roots of unity, $\sum|P_j|+\sum|R_j|\le p$; all these integers are divisible by $p$, and they are not all $0$ by (2.2). So exactly one of them is not $0$, and it is $\pm p$: all pieces are direct, or all are reflected, and all $\kappa_T$ are equal. Hence $\chi_T(j)$ does not depend on $T$. The corners of $\Delta$ are of the type $\{15^4\}$ or $\{30,30\}$. Let $T_1,T_2$ be the first two pieces at such a corner, starting from the side of
$\Delta$ that leaves the corner in the counterclockwise direction. They have the same orientation and the same corner $j$ there. Let $j_+$ and $j_-$ be the sides after and before this corner in the counterclockwise order around the piece. The side $j_+$ of $T_1$ lies on $\partial\Delta$, so its value is $1$; the side $j_-$ of the last piece at the corner lies on $\partial\Delta$, so its value is $1$; and the side $j_-$ of $T_1$ and the side $j_+$ of $T_2$ lie on the same ray, so their
values are opposite. Contradiction. $\square$

With Section 6 this proves Claim 1 for quadrilaterals.

## 8. Pentagons

We go through the cases of Lemma 4.3. In 8.1 $n$ is any odd number; in 8.2–8.4 $n=p\ge5$ is prime.

**8.1 Case (P1): the angles are $120,60,60,y,z$ in this order, $y+z=300$.** Call the corners $A,B,B',Y,Z$; the sides are $s_1=AB$, $s_2=BB'$, $s_3=B'Y$, $s_4=YZ$, $s_5=ZA$. *There is no such dissection with an odd number $n$ of pieces.*

*Geometry.* Extend $B'Y$ beyond $Y$ and $AZ$ beyond $Z$ to their intersection $O$; the triangle $YOZ$ has the angle $120$ at $O$. With $e=|YO|$, $f=|ZO|$ the trapezoid $ABB'O$ has the legs $s_1=s_3+e$, and $s_2=s_1+s_5+f$. So $e<s_1$ and $s_4<e+f<s_2$.

*Vertices.* $y$ and $z$ occur only at full vertices, since $180-y,180-z<60$. If $y\ne150$, the types with $Y$ or $Z$ are $\{Y,Z,60\}$ only (three angles $>120$ are too many; $2y+60h=360$ gives $y=150$; and $360-y$, $360-z$ lie strictly between $180$ and $240$ and are not multiples of $60$, so $Y$ or $Z$ cannot be the only angle $>120$). If $y=z=150$, they are $\{150,150,60\}$ ($210$ is not a multiple of $60$). By (1.4) a side $s_4$ is alone on its side of its wall, and it does not lie on $\partial\Delta$. If on every wall with a side $s_4$ on one side there is also a side $s_4$ on the other side, then the sides $s_4$ come in pairs and $n$ is even. So let $n$ be odd; we derive a contradiction.

*$y\ne150$.* Call a piece $T$ *unmatched* if there is no side $s_4$ on the other side of the wall $W$ of its side $s_4$. There is an unmatched piece $T$. Let its corners $Y,Z$ be at the vertices $V,V'$, the ends of $W$. The other side of $W$ consists of sides $s_1,s_3,s_5$ (since $s_2>s_4$). At $V$ (type $\{Y,Z,60\}$) the corner on the other side is $Z$ or a $60$, at $V'$ it is $Y$ or a $60$. The half types are $\{60,120\}$ and $\{60,60,60\}$. Go from $V$ to $V'$. The first side
on the other side is $s_5$ from $Z$ to $A$, or $s_1$ from $B$ to $A$, or $s_3$ from $B'$ to $Y$ (it starts at $Z$, $B$ or $B'$). After a side that ends at $A$ (angle $120$) the next one starts with an angle $60$: it is $s_1$ from $B$ to $A$ or $s_3$ from $B'$ to $Y$; and $Y$ can only be at the end $V'$. So all sides end at $A$ except the last one, which is $s_3$ and ends with its corner $Y$ at $V'$ (an end $A$ at $V'$ is not possible).
So there is a piece $T'$ with its corner $Y$ at $V'$ whose side $s_3$ lies on $W$ opposite to the side $s_4$ of $T$. At $V'$ the three corners are $Z$ (of $T$), $Y$ (of $T'$) and a $60$; $T$ and $T'$ are neighbours along $W$. So the side $s_4$ of $T'$ starts at $V'$ between $T'$ and the corner $60$. If $T'$ were matched, the side $s_4$ on the other side of its wall would have the corner $Z$ at $V'$; but there is a $60$. So $T'$ is unmatched.
Put $T'=\varphi(T)$. This is a map of the finite set of unmatched pieces into itself, so there is a cycle $U_1,\dots,U_r$ of unmatched pieces, $U_{i+1}=\varphi(U_i)$, $U_{r+1}=U_1$. Let $V_i$ be the vertex at the corner $Y$ of $U_i$; then $V_{i+1}$ is the vertex at the corner $Z$ of $U_i$, and $V_1V_2\cdots V_rV_1$ is a closed polygon with sides of length $s_4$. The piece $U_{i+1}$ lies on the other side of the line $V_iV_{i+1}$ than $U_i$, near $V_{i+1}$ it fills the angle $y$ between the rays $V_{i+1}V_i$ (its side $s_3$) and
$V_{i+1}V_{i+2}$ (its side $s_4$). So if $U_i$ is on the left of $V_iV_{i+1}$, the path turns at $V_{i+1}$ to the right by $180-y$, and $U_{i+1}$ is on the right of $V_{i+1}V_{i+2}$; then the path turns to the left by $180-y$, and so on. So $r$ is even and the sides have alternately two directions which differ by $180-y\in(0,60)$; their sum is not $0$. Contradiction.

*$y=z=150$.* Now $e=f$, $s_4=\sqrt3e$, and with $x=s_1$, $w=e$: $s=(x,s_2,x-w,\sqrt3w,s_2-x-w)$, and by 2.3 $\ell(s)=3x+i\sqrt3w$. By Lemma 2.3 $w/(\sqrt3x)\in\mathbb Q$. Scale so that $x=1$, $w=\sqrt3r$, $r\in\mathbb Q$, $r>0$. By (2.4) $L\in\mathbb Q$, and $A(s)=x(2s_2-x)-w^2=2s_2-1-3r^2=L^2/n$, so $s_2\in\mathbb Q$ and
$$s=(1,\;s_2,\;1-\sqrt3r,\;3r,\;s_2-1-\sqrt3r).$$
The irrational part of (1.2) gives $\Delta_3+\Delta_5=0$ for every wall. Take a wall with a side $s_4$ on one side and no $s_4$ on the other side. The first side contains only this $s_4$, so the other side contains no $s_3$ and no $s_5$, and no $s_2>s_4$; it consists of sides $s_1=AB$. At the ends of the wall (full vertices $\{150,150,60\}$) its corners are $60$. So the first side $s_1$ goes from $B$ to $A$, the next one again (half types as before), and the last one ends at $A$ and not at a $60$. Contradiction. $\square$

**8.2 Case (P3): $(60,90,150,120,120)$.** The solutions of the closing equations are $s_1=s_4+\frac12(s_3+s_5)$, $s_2=\frac{\sqrt3}2(s_5-s_3)$, and $\ell(s)=\frac32(s_3+s_5)-i\frac{\sqrt3}2(s_5-s_3)$. By Lemma 2.3 and $s_2>0$ we may scale such that $s_3=a-\sqrt3b$, $s_5=a+\sqrt3b$ with coprime positive integers $a,b$, $a>\sqrt3b$; then $s_2=3b$, $\ell(s)=3(a-ib)$, and $L=a_1a+a_4b\in\mathbb Z$ by (2.4). The area is
$A(s)=2s_4(a+\sqrt3b)+2\sqrt3ab+a^2-3b^2$, and it is $L^2/p$, a rational number. So $q_0:=s_4(a+\sqrt3b)+\sqrt3ab\in\mathbb Q$. With $r=\frac{q_0+3b^2}{a^2-3b^2}\in\mathbb Q$ this means $s_4=ra-(r+1)\sqrt3b$ and
$$s=\big((r+1)(a-\sqrt3b),\;3b,\;a-\sqrt3b,\;ra-(r+1)\sqrt3b,\;a+\sqrt3b\big),\qquad A(s)=(2r+1)a^2-(6r+9)b^2 .$$
From $s_1,s_4>0$ we get $r+1>0$ and $r(a-\sqrt3b)>\sqrt3b$, so $r>0$. Let $r=r_1/r_2$ with coprime positive integers. The irrational and the rational part of (1.2) are
$$\Delta_5-\Delta_3=(r+1)(\Delta_1+\Delta_4),\qquad a\big[(r+1)\Delta_1+r\Delta_4+\Delta_3+\Delta_5\big]+3b\Delta_2=0 .$$
The first one gives $\Delta_1+\Delta_4=r_2t$, $\Delta_5-\Delta_3=(r_1+r_2)t$ with $t\in\mathbb Z$, and then the second one becomes
$$a\big[(2r_1+r_2)t+\Delta_1+2\Delta_3\big]=-3b\,\Delta_2. \tag{8.1}$$
The angle $150$ occurs only at full vertices. So by (1.4) the sides $2$ and $3$ do not lie on $\partial\Delta$, and at most two of them lie on each side of a wall. The $p$ sides $2$ lie on walls and $p$ is odd; so there is a wall with $\Delta_2$ odd, $\Delta_2=\pm1$. By (8.1) $a\mid3b$, so $a\mid3$, and $a>\sqrt3b$ gives $a=3$, $b=1$. Now $A(s)=12r$ and
$$r_2L^2=12\,p\,r_1,\qquad L\in\mathbb Z .$$
Hence $p\mid r_1$ or $p\mid r_2$. If $p\mid r_2$, then $r_2\mid\Delta_1+\Delta_4$ and (1.3) give $t=0$ for all walls. If $p\mid r_1$ and $t\ne0$, then $|\Delta_5-\Delta_3|\ge r_1+r_2>p$, which contradicts (1.3). So in both cases $t=0$ for all walls, and all relations reduce to $\Delta_1+\Delta_4=0$, $\Delta_5=\Delta_3$, $\Delta_1+2\Delta_3+\Delta_2=0$. They do not contain $r$: the vectors $s$ with $a=3$, $b=1$ and arbitrary real $r$ lie in $\mathcal C\cap\mathcal V$. They are not proportional ($s_2=3$ is fixed and $s_1$ changes). This contradicts Lemma 1.2. $\square$

**8.3 Case (P2): $(60,90,120,150,120)$.** Here $s_1=s_4+\frac12(\sqrt3s_3+s_5)$, $s_2=\frac12(\sqrt3s_5-s_3)$ and $\ell(s)=\frac{\sqrt3}2\big[(s_3+\sqrt3s_5)+i(\sqrt3s_3-s_5)\big]$. By Lemma 2.3 $(\sqrt3s_3-s_5)/(s_3+\sqrt3s_5)$ is rational, say $h/g$ with coprime integers, $g>0$. So up to scaling $s_3=g+\sqrt3h$, $s_5=\sqrt3g-h$, $s_2=g-\sqrt3h$. Put $\xi=g+ih$; then $\ell(s)=2\sqrt3\xi$. By (2.4)
$$\lambda:=\tfrac{\sqrt3}2L=P\xi+R\bar\xi=a_1g-a_4h\in\mathbb Z,\qquad a_2g+a_3h=0. \tag{8.2}$$
The area is $A(s)=2s_4(\sqrt3g-h)+4(g^2-h^2)=L^2/p\in\mathbb Q$, so $s_4(\sqrt3g-h)\in\mathbb Q$, i.e. $s_4=\mu(\sqrt3g+h)$ with $\mu\in\mathbb Q$. Thus
$$s=\big((1+\mu)(\sqrt3g+h),\;g-\sqrt3h,\;g+\sqrt3h,\;\mu(\sqrt3g+h),\;\sqrt3g-h\big),\qquad |h|<g/\sqrt3,\ \mu>0,$$
$$2\lambda^2=3p\,\big[\mu(3g^2-h^2)+2(g^2-h^2)\big]. \tag{8.3}$$

*Step 1: $g+h$ is odd.* $a_1+a_2\equiv p\equiv1$ and $a_1\equiv a_3\pmod2$, because $P+R$ and $P-R$ are sums of $p$ numbers from $\{\pm1,\pm i\}$ that agree up to signs. From (8.2) $a_3=tg$, $a_2=-th$ with $t\in\mathbb Z$. So $1\equiv a_1+a_2\equiv t(g+h)\pmod2$.

*Step 2: $3\mid\lambda$.* Let $\rho_T$ be the direction of the side $1$ of $T$ (counterclockwise around $T$); it is a power of $e^{i\pi/6}$, the side $j$ of $T$ has the direction $\rho_Tu_j$ for direct and $\rho_T\bar u_j$ for reflected pieces, and $\kappa_T=\rho_T^3$. Write $s=\sqrt3s''+s'$ with rational $s''=((1+\mu)g,-h,h,\mu g,g)$ and $s'=((1+\mu)h,g,g,\mu h,-h)$. Since the relations (1.2) have integer coefficients, $s''\in\mathcal V$; and since $L\in\sqrt3\mathbb Q$,
$\sum_jx_j(S)s''_j=L/\sqrt3$ for each side $S$ of $\Delta$. Add the vectors $s''_j\cdot$(direction of the side $j$ of $T$) over all pieces and all $j$: on the walls everything cancels, and the sides of $\Delta$ contribute $\frac L{\sqrt3}(1+\omega+\omega^2)=0$. With $\sum_js''_ju_j=\zeta^{-1}\bar\xi$ (a direct calculation; `check_forms.py`) this says
$$P_1\zeta^{-1}\bar\xi+R_1\zeta\xi=0,\qquad P_1=\sum_{T\text{ direct}}\rho_T,\quad R_1=\sum_{T\text{ reflected}}\rho_T .$$
In the ring $\mathbb Z[e^{i\pi/6}]$ the element $\sqrt3$ is prime and the residue field is $\mathbb F_3(i)$ with $9$ elements; the complex conjugation fixes $\sqrt3$ and maps $i$ to $-i$, so it induces the non-trivial automorphism $x\mapsto x^3$ of this field. So $P\equiv\bar P_1$, $R\equiv\bar R_1\pmod{\sqrt3}$. Conjugate the last equation: $P\zeta\xi+R\zeta^{-1}\bar\xi\equiv0$. As $\zeta^2=\omega\equiv1\pmod{\sqrt3}$, $\lambda=P\xi+R\bar\xi\equiv0\pmod{\sqrt3}$, so $3\mid\lambda$.

*Step 3: the relations of the walls.* To the sides $1,\dots,5$ belong the numbers $\gamma=((1+\mu)\xi,\;i\xi,\;i\bar\xi,\;\mu\xi,\;\bar\xi)$, with $s_j=\sqrt3\,\mathrm{Re}\gamma_j+\mathrm{Im}\gamma_j$; since the real and imaginary parts are rational, (1.2) is equivalent to $\sum\Delta_j\gamma_j=0$, that is, with $\sigma=\Delta_1+\Delta_4$,
$$(\Delta_1+\mu\sigma+i\Delta_2)\,\xi+(\Delta_5+i\Delta_3)\,\bar\xi=0 . \tag{8.4}$$
Let $\mu=\mu_1/\mu_2$ with coprime positive integers. Multiplying by $\mu_2$ we see that $\mu_2$ divides $\mu_1\sigma\xi$ in $\mathbb Z[i]$; $g,h$ are coprime, so $\mu_2\mid\sigma$. *$p\nmid\mu_2$:* otherwise $\sigma=0$ for all walls by (1.3); then (8.4) does not contain $\mu$, and the vectors $s$ with the same $g,h$ and all real $\mu$ lie in $\mathcal C\cap\mathcal V$ (they are not proportional: $s_2$ is fixed and $s_1$ changes), which contradicts Lemma 1.2. So (8.3), multiplied by $\mu_2$, gives $p\mid\lambda$. Together with Step 2 and $\lambda>0$:
$$\lambda\ge3p. \tag{8.5}$$
We exclude three special cases. *$\mu=1$:* $2\lambda^2=3p(5g^2-3h^2)$, where the left side is even and the right side is odd by Step 1. *$(g,h)=(1,0)$:* $\lambda=a_1\le p$. *$(g,h)=(2,\pm1)$:* $\lambda\le2|a_1|+|a_4|\le2p$, because $|a_1|+|a_4|\le|\mathrm{Re}P|+|\mathrm{Im}P|+|\mathrm{Re}R|+|\mathrm{Im}R|\le p$. So none of these cases occurs.

*Step 4: an upper bound for $\lambda$.* The angle $150$ occurs only at full vertices, so by (1.4) the sides $3$ and $4$ do not lie on $\partial\Delta$, and on each side of a wall there are at most two of them; so $|\Delta_3|,|\Delta_4|\le2$. In 2.2 $\eta_3=\chi(e^{i150^\circ})=i$ and $\eta_4=\chi(-1)=-1$, so (2.1) for $j=4$ and $j=3$ says
$$-(P+R)=\sum_W\chi(W)\Delta_4(W),\qquad i(P-R)=\sum_W\chi(W)\Delta_3(W).$$
Take real parts of the first equation and of the second one multiplied by $-1$: $a_1=-\sum\mathrm{Re}\chi(W)\,\Delta_4(W)$, $a_4=\mathrm{Im}(P-R)=-\sum\mathrm{Re}\chi(W)\,\Delta_3(W)$. Hence by (8.2)
$$\lambda\le\sum_W\big|g\Delta_4(W)-h\Delta_3(W)\big|. \tag{8.6}$$
We claim that for every wall
$$|g\Delta_4-h\Delta_3|<3|\Delta_5|\quad\text{or}\quad g\Delta_4-h\Delta_3=0. \tag{8.7}$$
Since every piece has only one side $5$, $\sum_W|\Delta_5(W)|\le p$, and (8.6), (8.7) give $\lambda<3p$, which contradicts (8.5). So it remains to prove (8.7).
$\nu:=g^2+h^2$ is odd, and $g,h$ are coprime, so $\xi$ and $\bar\xi$ are coprime in $\mathbb Z[i]$. $X:=\Delta_1+\mu\sigma$ is an integer. By (8.4) there is $\theta=\theta_1+i\theta_2\in\mathbb Z[i]$ with $X+i\Delta_2=\bar\xi\theta$, $\Delta_5+i\Delta_3=-\xi\theta$; so
$$\Delta_5=-(g\theta_1-h\theta_2),\qquad\Delta_3=-(g\theta_2+h\theta_1).$$
*$\theta=0$:* $X=\Delta_3=\Delta_5=0$. $X=0$ means $\Delta_1=-\mu\sigma$ and $\Delta_4=(1+\mu)\sigma=(\mu_1+\mu_2)\sigma/\mu_2$. If $\sigma\ne0$, then $|\Delta_4|\le2$ gives $\mu_1=\mu_2=1$, excluded. So $\Delta_4=0$ and (8.7) holds.
*$\theta\ne0$, $\theta_1=0$:* $g|\theta_2|=|\Delta_3|\le2$, so $g\le2$; since $|h|<g/\sqrt3$ and $g+h$ is odd, $(g,h)=(1,0)$ or $(2,\pm1)$, excluded.
*$|\theta_1|\ge2$:* put $\varrho=g\theta_2+h\theta_1$, $|\varrho|\le2$. Then $g\theta_1-h\theta_2=(\nu\theta_1-h\varrho)/g$, so $|\Delta_5|\ge(2\nu-2|h|)/g\ge2g$, and $|g\Delta_4-h\Delta_3|\le2g+2|h|<4g<3|\Delta_5|$.
*$|\theta_1|=1$, $\theta_2\ne0$:* $g-|h|\le|\varrho|\le2$ and $|h|<g/\sqrt3$ give $g\le4$; as $g+h$ is odd and $g,h$ are coprime, $(g,h)\in\{(2,\pm1),(4,\pm1)\}$ or $h=0$, $g=1$; $(4,\pm1)$ violates $g-|h|\le2$, the others are excluded.
*$|\theta_1|=1$, $\theta_2=0$:* $|\Delta_5|=g$, $|\Delta_3|=|h|\le2$, and $|g\Delta_4-h\Delta_3|\le2g+h^2$. This is $<3g$: if $h=0$ clearly; if $|h|=1$, because $g\ge2$; if $|h|=2$, then $g>2\sqrt3$ and $g$ is odd, so $g\ge5>h^2$. This proves (8.7). $\square$

**8.4 Case (P4): the angles are $a,b,c,d,e=30,90,120,135,165$.** We write $|ab|$ for the side between the angles $a,b$, etc. Recall from the proof of Lemma 4.3: the half types are $\{a^6\},\{a^3,b\},\{b,b\},\{a^2,c\}$; $d,e$ occur only at full vertices, of the types $\{e,e,a\},\{e,d,a,a\},\{d,d,b\},\{d,d,a^3\}$. By (1.4) the sides with an end $d$ or $e$ do not lie on $\partial\Delta$, and there are at most two of them on each side of a wall.
All angles are multiples of $15$, and Lemma 7.1 holds with $K=\mathbb Q(\sqrt2,\sqrt3)$.

**Lemma 8.4.** In the orders $(a,b,d,e,c)$ and $(a,b,e,d,c)$, with $n$ odd, $|de|=\kappa|bd|$, resp. $|de|=\kappa|be|$, with $\kappa\in\{1,2\}$ (this $\kappa$ has nothing to do with $\kappa_T$).

*Proof.* The closing equations give for $(a,b,d,e,c)$: $|ca|=2|bd|+\sqrt2|de|+|ec|$ and $|ab|=\frac{\sqrt2}2|de|+\frac{\sqrt3}2(|ec|+|ca|)$; for $(a,b,e,d,c)$: $|ca|=2|be|+2\cos15^\circ|de|+|dc|$ and $|ab|=\sin15^\circ|de|+\frac{\sqrt3}2(|dc|+|ca|)$. So $|ab|,|ca|>|de|$. Both ends of a side $de$ are at the ends of its wall, so it is alone on its side of the wall. As $n$ is odd and no side $de$ lies on $\partial\Delta$, there is a wall with exactly one side $de$. The sides on the other side of this wall have the sum $|de|$;
they are among $bd,ec$, resp. $be,dc$. Each of these has an end $d$ or $e$, so there are at most two of them, and both ends of the wall are full vertices with an angle $d$ or $e$. An angle $c$ does not occur there; so if there is one side, it is $bd$, resp. $be$. If there are two sides, the vertex between them is a half vertex with two corners from $\{b,c\}$ side by side, and the only such half type is $\{b,b\}$ ($90+120>180$); so there are two sides $bd$, resp. $be$. $\square$

**Lemma 8.5** (exact computation, `sporadic.py`). (i) Let the order be $(a,b,d,e,c)$ or $(a,b,e,d,c)$, $\kappa\in\{1,2\}$, and let $\Pi$ be the plane of closed pentagons with the relation of Lemma 8.4. For $x,x'\in\mathbb Q$ let $G(x,x')\in K$ be the value of $A$ at the vector $\ell_0(q_1)q_0-\ell_0(q_0)q_1$, where $\ell_0(s)=x|ab|+x'|ca|$ and $q_0,q_1$ is the basis of $\Pi$ used in the program (it is integral at all primes $\mathfrak p$ over $p\ge5$ and stays a basis of the corresponding plane modulo $\mathfrak p$, because the pivots by which the program divides have norms with the prime factors $2,3$ only; checked by the program). Write $G=G_1+\sqrt2G_2+\sqrt3G_3+\sqrt6G_6$ with quadratic forms over
$\mathbb Q$. Then for every prime $p\ge5$ the forms $G_i$ modulo $p$ have no common zero $(x,x')\ne(0,0)$ in $\mathbb F_p^2$: the greatest common divisor of the numerators of their resultants is $1$, and the denominators contain only the primes $2,3$.
(ii) Let the order be $(a,b,e,c,d)$ or $(a,b,d,c,e)$ and let $\Pi$ be the plane of closed pentagons with $|ab|=0$. Let $\delta\in\mathbb Z^4\setminus0$ be a difference of two vectors in $\mathbb Z^4_{\ge0}$ with coordinate sum $\le2$, and let $\ell_\delta$ be the linear form with the coefficients $\delta$ in the four sides other than $ab$. Then $A$ at the zero of $\ell_\delta$ on $\Pi$ (given by the same formula) is a number $G_\delta\in K$ whose four coordinates with respect to $1,\sqrt2,\sqrt3,\sqrt6$ are not all divisible by $p$, for every prime $p\ge5$.

*Conclusion for $(a,b,d,e,c)$ and $(a,b,e,d,c)$.* Only the sides $ab$ and $ca$ lie on $\partial\Delta$: $L=x|ab|+x'|ca|$ for each side $S$ of $\Delta$, with $x,x'\ge0$ depending on $S$. There is a side $S$ with $(x,x')\not\equiv(0,0)\pmod p$; otherwise each of the three sides of $\Delta$ would contain at least $p$ sides of pieces, but there are only $2p$ sides $ab,ca$. For $\bar s$ as in Lemma 7.1 we have $\bar s\in\Pi$ modulo $\mathfrak p$ (Lemma 8.4), $x|ab|+x'|ca|=0$ and $A(\bar s)=0$. As in 7.3, $G(x,x')=0$ in
$\mathbb F$, for all $\mathfrak p\mid p$. Since $p$ is unramified, $G_i(x,x')\equiv0\pmod p$ for all $i$, which contradicts Lemma 8.5(i).

*Conclusion for $(a,b,e,c,d)$ and $(a,b,d,c,e)$.* Only sides $ab$ lie on $\partial\Delta$. So $L=x|ab|$ with the same $x$ for the three sides of $\Delta$, and $3x\le p$; hence $x$ is a unit modulo $p$. So $\bar s$ in Lemma 7.1 has $|ab|=0$, i.e. $\bar s\in\Pi$ modulo $\mathfrak p$. Let $W$ be a wall and let $\delta$ be the vector of the numbers $\Delta_j(W)$ for the four other sides; each of them has an end $d$ or $e$, so $\delta$ is a difference as in Lemma 8.5(ii), or $0$. (1.2) gives $\ell_\delta(\bar s)=0$. If $\delta\ne0$, then $G_\delta=0$ in $\mathbb F$ for all
$\mathfrak p\mid p$, so $p$ divides all coordinates of $G_\delta$, which contradicts Lemma 8.5(ii). So $\delta=0$, and then also the number for $ab$ is $0$, for all walls. Hence $\mathcal V=\mathbb R^5$, which contradicts Lemma 1.2. $\square$

This completes the proof of Claim 1: pieces have at most five sides (Lemma 1.1); triangles are excluded by Section 5, quadrilaterals by Sections 6 and 7 with Proposition 3.2 and Lemmas 4.1, 4.2, and pentagons by Section 8 with Lemma 4.3. $\blacksquare$

## 9. The number $7$ by enumeration (Claim 3)

This is independent of Sections 2–8. Let $\Delta$ be dissected into $n$ congruent convex $k$-gons, $k\le5$. *Dual graph:* the vertices are the $n$ pieces and the three sides of $\Delta$; two pieces are joined if they have a common segment, a piece and a side of $\Delta$ are joined if they have a common segment, and the three sides of $\Delta$ are joined to each other. This is a simple plane graph; its faces are the vertices of the dissection (at a vertex $v$ the pieces around $v$, a flat one included, and the sides of $\Delta$ through $v$) and one
more triangular face formed by the three sides. Two faces have at most a vertex or an edge in common: if two pieces (or a piece and a side of $\Delta$) both contain the vertices $v\ne v'$, they contain the segment $vv'$, so they are neighbours along a segment with the ends $v,v'$ (it has no vertex in its interior), and nothing else contains it; two sides of $\Delta$ have only one common point; and the additional face meets the face $v$ only in the sides of $\Delta$ through $v$. So the graph is $3$-connected (all faces have at least three vertices, all face boundaries are cycles, and two faces meet in a vertex, an edge or not at all). The degree of a piece is the number of vertices on its boundary, so it is $\ge k$, and at exactly (degree $-k$) of them the piece is flat; these are inner vertices and at
each of them only one piece is flat.
`types.cpp` lists all these graphs with a marked triangular face up to isomorphism: all simple triangulations of the sphere with $n+3$ vertices are found from one of them by edge flips (Wagner's theorem), and then edges are deleted one after the other as long as the graph remains $3$-connected, the marked face remains, and the degrees of the pieces remain $\ge k$. Every graph is reached, since in a $3$-connected plane graph a diagonal can be added to any face with more than three vertices without losing these properties (its ends are not adjacent before, otherwise they would separate the graph). `search.cpp` runs through all choices of the flat angles and all labellings of the corners of the pieces by $1,\dots,k$
(rotations and reflections; the first piece has the identity labelling) and tests with exact rational arithmetic whether there are angles $0<\alpha_j<180$ with the right sums at all vertices, and then whether there are $s_j>0$ such that all walls have the same length on both sides with the vertices on the wall in the prescribed order, and the three sides of $\Delta$ are equal. A pattern in which the collinear segments form a closed chain is impossible and is dropped. Results for $n=7$ (less than one minute in total):

| $k$ | graphs with marked face | patterns of flat angles | labellings with possible angles | also with possible sides |
|---|---|---|---|---|
| 5 | 0 | – | – | – |
| 4 | 1893 | 18484 | 84735 | 1 |
| 3 | 286748 | 27753 | 95965 | 206 (7 systems) |

The surviving system for $k=4$ has the angles $60,60,120,120$ and the sides $s_1=s_4$, $s_2=2s_4$, $s_3=s_4$; a trapezoid with these angles has equal legs $s_2=s_4$, a contradiction. The systems for $k=3$: angles $60,30,90$ with three equal sides, and angles $60,60,60$ with one of the relations $s_1=s_2+s_3$, $s_2=s_1+s_3$, $s_3=s_1+s_2$ or with $s$ proportional to $(1,1,2)$, $(1,2,1)$, $(2,1,1)$; none of these triangles exists. So there is no dissection into $7$ congruent convex pieces. For $n=5$ the numbers are $26,55,332,0$ for $k=4$ and $1448,215,44,2$ for $k=3$ (both times angles $30,60,90$
and two equal sides), and there is no graph for $k=5$. Controls: for $n=3$ the program finds the family $(60,\theta,120,180-\theta)$ with $s_2=s_3$, the kites, the trapezoids $60,60,120,120$ and the triangles $30,30,120$; for $n=4$, $k=3$ it finds the equilateral triangles (and some systems that no triangle satisfies).

*A further check of Section 8.* `search.cpp` was also applied to the pentagons with $8\le n\le13$; for $n\geq9$ the lists of graphs were made with the generator plantri of Brinkmann and McKay. The numbers of graphs are $0,1,4,36,215,1193$, and there is no system with possible sides except for $n=9$, where the four systems contradict $s_2>s_1$ in case (P1) or $s_1>s_4$ in case (P2). This is not used in the proof.

## 10. What the result says about the problem on the sheet

The question is for which $n$ an equilateral triangle can be divided into $n$ congruent, possibly disconnected polygons. For *convex* pieces, Claim 1 answers it negatively for all primes $p\ge5$; so $7,11,13,17,19$, five of the six undecided values $n\le20$, are impossible with convex pieces, and infinitely many $n$ are impossible with convex pieces. Before, only $5$ was known to be impossible for convex pieces (Z. He, by a computation), and all primes $>3$
for triangular pieces (Beeson). The result does not decide $7\in S$ for non-convex or disconnected pieces; note that $5\in S$ with disconnected pieces although $5$ is impossible with convex ones.

*What stays open.* Composite $n$ with convex pieces (for example $10,14,15,20$); connected non-convex pieces; disconnected pieces. By-products for all $n$: the list of angles in Claim 2; for odd $n$ there are no pieces with the angles $\{30,90,120,120\}$, $\{60,60,90,150\}$, no right trapezoids $(60,90,90,120)$, no trapezoids $(60,30,150,120)$ and no pentagons $(120,60,60,y,z)$ (Sections 6.3, 7.1, 8.1); $N_1N_{-1}=3n$ for the quadrilaterals $(60,\theta,120,180-\theta)$ in 6.2.

## 11. Literature

Read: the sheet N230 and its audit records; Beeson, arXiv:1812.07014v4 (abstract, Sections 1–3, statement of the theorems); Laczkovich, *Tilings of convex polygons with congruent triangles*, Discrete Comput. Geom. 48 (2012), 330–372 (introduction, Section 2); the abstract of He's manuscript (10 December 2026) and the question 3922559 on Mathematics Stack Exchange; the sweeps of 21 December in `catalog/recheck/`. Searched (22 December 2026): combinations of
"equilateral triangle", "congruent convex", "prime number of pieces", "quadrilaterals", "pentagons", "7 pieces", "square into an odd number of congruent" on the web and arXiv.

* Claim 1 for triangles: KNOWN (Beeson 2018/2026, formalized). Our proof is different in the angle classification, but the sign argument in (T1) is close to Beeson's: his "coloring number" $M$ is our $N_{-1}$, and his coloring equation is (2.3) for $Z=-1$.
* Claim 1 for $k\ge4$: NEW AS FAR AS WE CAN TELL. For $n=5$ it is He's result (unrefereed; repeated by us in Section 9).
* Claim 2: for $k=3$ the possible triangles are known by Laczkovich (1995, 2012), who gets a sharper list by using conjugate tilings; that the counting of angles alone leaves only three sporadic sets seems not to be stated there. For $k=4,5$ NEW AS FAR AS WE CAN TELL.
* Claim 3: NEW AS FAR AS WE CAN TELL; the method (dual graphs, exact linear algebra) is the one used for $n=5$ by He and in `catalog/recheck/code_N230_five/`; the enumeration by edge deletion with the degree condition makes $n=7$ easy.
* The analogous question for the square (is every dissection into an odd number of congruent convex pieces one into rectangles?) is a conjecture of Yuan, Zamfirescu and Zamfirescu (2016, prime numbers) and of Rao, Ren and Wang (arXiv:2001.03289); Maldonado and Roldán-Pensado (arXiv:2104.04940) proved it for $7$ and $9$ pieces by an enumeration of graphs similar to Section 9. These papers do not treat triangles. Nandakumar's question 488829 on MathOverflow asks which triangles can be divided into congruent quadrilaterals at all.
* Credit for tools: Minkowski's inequality for mixed areas (equality case); Wagner's theorem on flips; homomorphisms of the group of directions as invariants of tilings are classical (Dehn, Hadwiger, Conway–Lagarias).

## 12. Steps to attack

1. Lemma 1.2: gluing along walls when several walls cross at a full vertex (walls end there by definition), and the use of the equality case of Minkowski's inequality.
2. Lemma 2.1: well-definedness, in particular for multipliers that do not come from a homomorphism (used only in (T1), (T2) and 6.2).
3. The case distinctions in Section 3.1, 3.2 (they were compared with a numerical search over all angles with denominators up to 120).
4. Proposition 3.3: that a basic optimal solution suffices, and Step 2.
5. Lemma 7.1, Lemma 7.2 and Lemma 8.5: that vanishing at all primes over $p$ gives the vanishing of the four rational components, and the exact computations.
6. 8.3: Step 2 (divisibility by $3$) and the inequality (8.7).
7. Lemma 4.3, the four excluded orders of $30,90,120,135,165$.

## 13. Proposed text for the sheet (LaTeX)

```latex
\begin{theorem*}[no prime number of convex pieces]
Let $p\ge5$ be a prime number. An equilateral triangle cannot be divided into $p$ congruent convex polygons
(reflected copies are allowed, and the pieces need not meet edge to edge). In particular $7,11,13,17,19$ are
impossible with convex pieces. The prime numbers that occur for convex pieces are $2$ and $3$.
\end{theorem*}
\noindent For triangular pieces this is Beeson's theorem \cite{Bee2}; for $p=5$ it was obtained by Z.~He \cite{He5}.
For pieces with at least four sides and $p\ge7$ it is new as far as we can tell.

\smallskip
\noindent\emph{Idea of the proof.} Counting angles shows that the pieces have at most five sides, and that their
angles are $\{60,120,\theta,180-\theta\}$ or one of nine other sets for quadrilaterals, $\{60,120,x,y,z\}$ with
$x+y+z=360$ or one of two other sets for pentagons (degrees; for every number $n$ of pieces). Let $\chi$ be a
homomorphism from the group of directions to the roots of unity with $\chi(-1)=-1$ and $\chi(e^{2\pi i/3})=1$. If we
add $\chi$(direction)$\cdot$length over the boundaries of all pieces, everything inside cancels, and the sides of the
triangle give $3L$. For the angles $60,\theta,120,180-\theta$ this gives two integers $N_1,N_{-1}$, sums of $n$ signs, with
$N_1N_{-1}=3n$. If $n=p$ is a prime, one of them is $p$, so all signs are equal; then there is only one inner
vertex where three angles $120$ meet, all other vertices are of two kinds, and the lengths along the segments of the
dissection contradict the shape of the pieces. For the finitely many special angles the side lengths lie in a fixed number field, and the
equation $L^2=p\cdot\mathrm{area}$ shows that every nontrivial integer relation between the side lengths has more than $p$ terms, or
that all signs are equal. In the first case all segments of the dissection carry only trivial relations, and
the shape of the pieces could be varied; this is impossible by the equality case of Minkowski's inequality for
mixed areas. Three finite steps were done by exact computation. For $n=7$ a complete
enumeration ($1893$ dual graphs for quadrilaterals, none for pentagons) gives a second proof.

\smallskip
\noindent\textbf{Still open.} Composite numbers of convex pieces (the smallest are $10$, $14$, $15$), and all questions about
non-convex or disconnected pieces, in particular whether $7\in S$.
```

Bibliography entries to add: none (Beeson and He are already on the sheet); for the tool: R. Schneider, *Convex Bodies: The Brunn–Minkowski Theory*, 2nd ed., Cambridge University Press 2014, Theorem 7.2.1 (Minkowski's inequality with the equality case; for the plane).

## Errata after the audit (22 December 2026, 11:46 PT; added by the recorder, the text above is unchanged)

Audited version: md5 c4c5ce80d097a78f03227f585fcfa7e2. No statement and no step of a proof changes; all points are credits or wording. Sources: `audit_hostile_A.md`, Section 6 (R1–R4, O1, O2), and for E5 the first audit of the paper `paper/congruent-convex-pieces` (issue M1), compared with the source by the recorder.

- **E1 (Section 11; R1).** The author of question 3922559 on Mathematics Stack Exchange (RavenclawPrefect, November 2020) had noted that convex pieces are polygons, and had proved that no triangle is a union of five convex pentagons with disjoint interiors.
- **E2 (Section 11; R2).** Z. He, *No equilateral triangle splits into five congruent convex pieces*, 10 December 2026, unrefereed, is now paper WRS-P006018, version 1, in the series World Research State; the Zenodo record (DOI 10.5281/zenodo.25035492) was removed. He settles the complete case n = 5: quadrilaterals by an enumeration, triangles by Theorem 3 of Beeson–Roşu, more sides by the answer of 2020.
- **E3 (Section 13; R3).** The sentence "every nontrivial integer relation between the side lengths has more than p terms, or that all signs are equal" is not exact: for θ = 30 a relation with exactly p terms is excluded separately (6.3), and case (P2) uses another estimate (8.3). The text in Section 13 is replaced by the one on the sheet N230.
- **E4 (Sections 2, 13; R4).** For triangular pieces with an angle 60 and values ±1 the identity (2.3) is the "coloring equation" of Beeson (arXiv:1812.07014v4, Theorem 1); his proof is the same argument in this case.
- **E5 (Sections 2, 11).** The sum of χ(direction)·length over the sides of a polygon, for a multiplicative function χ with χ(−1) = −1, and its additivity for dissections are in M. Laczkovich, *Tilings of convex polygons with congruent triangles*, Discrete Comput. Geom. 48 (2012), 330–372, Section 4, formula (14), where they are used for triangular pieces. So the identity (2.2) for the multipliers of Example A is not new as a tool. The words "homomorphisms of the group of directions as invariants of tilings are classical (Dehn, Hadwiger, Conway–Lagarias)" in Section 11 do not say this clearly enough. New are the use for quadrilaterals and the multipliers that do not come from a homomorphism (6.2).
- **E6 (optional; O1, O2).** Claims 1–3 hold for arbitrary convex pieces, since these are polygons. Section 5 uses no result of Beeson.

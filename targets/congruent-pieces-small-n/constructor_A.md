Curated by Paata Ivanisvili

# N230 — An equilateral triangle cannot be cut into $p$ congruent convex polygons when $p\ge5$ is prime

Problem N230 (catalog id W001-Q2), constructor A. Started 04:34 PT, this version 06:28 PT, 22 December 2026.

**Status: PROVED.** For every prime $p\ge5$ there is no dissection of an equilateral triangle into $p$ pairwise congruent convex polygons (reflected copies allowed, pieces need not meet
edge to edge). In particular $7,11,13,17,19$ are not possible with convex pieces, and infinitely many numbers are not possible with convex pieces. The proof is by hand except for three finite
computations in exact arithmetic (Sections 3.4, 7.3 and 8.4; scripts in `code_A/`, together about three minutes). For $n=7$ there is a second, independent proof by a complete enumeration (Section 9).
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
| Claim 1 | [proved]; uses exact computations at Lemma 3.6 (pentagon angles), Lemma 7.3 and Lemma 8.5 |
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
flat. The vertices are of three kinds: the three corners of $\Delta$ (angle sum $\tau=60$); *half vertices*, that is, points in the open sides of $\Delta$ and inner vertices with a flat piece ($\tau=180$); *full vertices*, the other inner
vertices ($\tau=360$). Here $\tau=\tau(v)$ is the sum of the angles of the pieces that have a corner at $v$. Let $c(v)$ be the number of these pieces and $m(v)=(m_1,\dots,m_k)$ the *type* of $v$: $m_j$ is the number of corners with number $j$ at $v$. Then
$$\sum_v m(v)=n\,(1,\dots,1),\qquad m(v)\cdot\alpha=\tau(v). \tag{1.1}$$
Let $H,F$ be the numbers of half and full vertices. The *excess* $e(v)$ is $c(v)-1$, $c(v)-2$, $c(v)-3$ at corners of $\Delta$, half vertices, full vertices; it is $\ge0$ because all angles are $<180$. Let $E=\sum_ve(v)$.

**Lemma 1.1.** $F=n(k-4)+1+E$ and $H=n(6-k)-3-2E$. Hence $k\le5$. If $k=4$, there is a full vertex with exactly three corners. If $k=5$, there are at least $n+1$ full vertices with exactly three corners.

*Proof.* The sum of all angles gives $n(k-2)=1+H+2F$; the number of all corners is $nk=3+2H+3F+E$. Eliminate $H$ or $F$. For $k\ge6$ we would get $H<0$. A full vertex with more than three corners contributes at least $1$ to $E$, so at least $F-E=n(k-4)+1$
full vertices have exactly three corners. $\square$

**1.2 Walls.** The union of the boundaries of the pieces inside $\Delta$ is divided by the vertices into *edges*; an edge lies on one side of exactly two pieces. At an inner half vertex $v$ the two edges that lie on the flat side at $v$ are called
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
same pattern: by (1.2) for $s+\varepsilon v$ the left and the right side of each wall still have the same length, and for small $\varepsilon$ the vertices on a wall keep their order. All angles are unchanged, so the angle sum is still $360$ at all inner vertices ($180$ on one side of a flat piece) and
$180$, $60$ at the vertices on the boundary. We get a flat closed disc whose boundary consists of three straight segments with angles $60$. Its developing map is a local homeomorphism into the plane that maps the boundary bijectively onto the boundary of an equilateral triangle; so it is a bijection onto this triangle. So $nA(s+\varepsilon v)=L_\varepsilon^2$, where $L_\varepsilon=L+\varepsilon L(v)$ depends affinely on $\varepsilon$.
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
$T_0$ requires. Since $\Delta$ is simply connected, the values are determined by one of them without contradiction. By (M1) for the vertices on $\partial\Delta$ all sides on $\partial\Delta$ have the same value; normalize it to $1$. In Example A the numbers $\chi(u)$ have the properties (a), (b), (c), because $\chi(\omega)=1$. $\square$

**2.2 The basic identity.** Put $\eta_1=1$, $\eta_{j+1}=-\eta_jc_{j+1}^{-1}$, and $\kappa_T=\chi_T(1)$. Then $\chi_T(j)=\kappa_T\eta_j$ for direct and $\chi_T(j)=\kappa_T\bar\eta_j$ for reflected pieces. In Example A, $\eta_j=\chi(u_j)$. Give each wall $W$ a direction and let $\chi(W)$ be the value of its edges. The sides of the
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
$\partial\Delta$ and next to a negative flat side, and negative next to a positive flat side. (iii) The value $c(v)+1$ is impossible, so all flat sides are negative. If the negative side of a wall had an interior vertex, the opposite side, which is positive, would be flat there. $\square$

**2.3 Angles that are multiples of $30$.** Then $u\mapsto u^3$ is a homomorphism as in Example A: $c=i,-1,-i,1,i$ for the angles $30,60,90,120,150$. Here $\kappa_T\in\{\pm1,\pm i\}$ and $P,R\in\mathbb Z[i]$. Write $P+R=a_1+ia_2$, $P-R=a_3+ia_4$, $\ell(s)=\ell_1+i\ell_2$ with real $\ell_1,\ell_2$. Then (2.2) says
$$a_1\ell_1-a_4\ell_2=3L,\qquad a_2\ell_1+a_3\ell_2=0. \tag{2.4}$$

**Lemma 2.3 (parity).** Let all angles be multiples of $30$ and let $n$ be odd. Then $\ell_1$ and $\ell_2$ are linearly dependent over $\mathbb Q$.

*Proof.* Otherwise $a_2=a_3=0$, so $P=\frac12(a_1+ia_4)$ and $R=\frac12(a_1-ia_4)=\bar P$. Since $\kappa_T\in\{\pm1,\pm i\}$, the number of direct pieces is $\equiv\mathrm{Re}P+\mathrm{Im}P$ and the number of reflected pieces is $\equiv\mathrm{Re}R+\mathrm{Im}R\equiv\mathrm{Re}P+\mathrm{Im}P\pmod2$. So $n$ is even. $\square$

## 3. The angles (proof of Claim 2)

**In this section the unit of angle is $60^\circ$.** So $\sum\alpha_j=3(k-2)$, $0<\alpha_j<3$, and the types satisfy $m\cdot\alpha=\tau$ with $\tau=1$ (corner of $\Delta$), $3$ (half), $6$ (full). We only use the following consequence of (1.1): $\alpha$ is *balanced*, that is, there are finitely many vectors
$m(v)\in\mathbb Z_{\ge0}^k$ with $m(v)\cdot\alpha\in\{1,3,6\}$, three of them with the value $1$, whose sum is a multiple of $(1,\dots,1)$. Hence:

*(3.1) If $w\in\mathbb R^k$ and $\sum w_j=0$, then $\sum_vw\cdot m(v)=0$.*

By a corner vertex we mean a corner of $\Delta$. In the proofs of Propositions 3.1 and 3.2 the letters $k,l,m,\dots$ denote numbers of corners at a vertex, not the number of sides of $Q$. In particular some angle is $\le1$. For $k=4$ we also use that there is a full vertex with exactly three corners, and for $k=5$ that there are more than $n$ of them (Lemma 1.1). We write $D$, $t$ for integers.

### 3.1 Triangles

**Proposition 3.1.** Let $k=3$ and $a\le b\le c$ be the angles. If none of them is $1$ or $2$, then in degrees they are $30,45,105$ or $12,72,96$ or $30,40,110$.

*Proof.* Let $(k,l,m)$ be the numbers of the angles $a,b,c$ at a vertex. Since $c=3-a-b$, $(k-m)a+(l-m)b=\tau-3m$. By (3.1) the sum of the left sides over all vertices is $0$. We have $c>1$, so the corner vertices have $m=0$ and contribute $1$ each. So there is a vertex with $3m>\tau$; it is a half vertex with $m=2$ or a full vertex with $m\ge3$. In the
first case $(2k,2l,4)$ has the value $6$. Hence there are $k,l\ge0$ and $m\ge3$ with
$$ka+lb+mc=6. \tag{3.2}$$
$m\ge6$ is impossible as $c>1$. If $m=5$, then $b\le c\le\frac65$, $a\ge\frac35$; but the corner vertices contain only angles $<1$, so two of them of size at most $\frac12$, a contradiction. So $m\in\{3,4\}$. Let $q=3m-6\in\{3,6\}$, and let $(m_1,m_2,0)$ be the type of a corner vertex, $m_1a+m_2b=1$. From (3.2), $(m-k)a+(m-l)b=q$, so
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
$\frac32D=\beta(l+m)+(\ldots)\le\frac12(D+\frac23\tau-2q)+\frac q2-k$, with strict inequality if $l+m>0$; so $2D\le\frac23\tau-q-2k$, and $\tau=6$, $D=1$, $l+m=5-2q$, $q\le1$, $k=0$ ($k\ge1$ would give $l+m=0$). If $q=1$: $l+m=3$, $\beta l+\gamma m=1$. If $q=0$: $l+m=5$, $\beta l+\gamma m=\frac32$. With $\gamma=\frac12-\beta$ and $\frac14\le\beta<\frac12$ the solutions are: $q=1$, $l=3$, $\beta=\frac13$; $q=0$, $l=4$, $\beta=\frac13$; $q=0$, $l=5$, $\beta=\frac3{10}$.
So in degrees the angles are $60,72,78,150$ or $60,70,80,150$. For $60,72,78,150$ all half and full types are $(3,0,0,0),(0,5,0,0),(1,0,0,2),(1,1,1,1),(1,2,2,0),(6,0,0,0)$; they satisfy $m_2\ge m_3$, so by (3.1) $m_2=m_3$ always, and $(0,5,0,0)$, the only type with $D\ge1$, does not occur. For $60,70,80,150$ the types are
$(3,0,0,0),(0,3,0,1),(0,4,1,0),(1,0,0,2),(1,1,1,1),(1,2,2,0),(2,0,3,0),(6,0,0,0)$, with $D=-2,1,1,0,0,0,-1,-4$ and $m_2-m_3=0,3,3,0,0,0,-3,0$. By (3.1) the type $(2,0,3,0)$ occurs as often as the second and third together, so $\sum D\le0$. Contradiction.

*I.3: $x>1$.* One of $y,z$ is $\le1$, say $y$. Then $z=3-\frac x2-y\ge2-\frac x2\ge\frac54$, so the corner vertices contain only angles $y=\frac1r$; since $y\ge\frac32-\frac x2\ge\frac34$, $y=1$. So the angles are $a=1$, $x=1+2\beta$, $z=\frac32-\beta$, $P=\frac52-\beta$ with $0<\beta\le\frac14$. Let now $(k,l,m,q)$ be the numbers of $a,x,z,P$, and $g=2l-m-q$. Then
$$\beta g=\tau-k-l-\tfrac32m-\tfrac52q,\qquad\sum g=0. \tag{3.8}$$
If $g=0$ at all vertices, then $\tau=k+4l+q$ and $m+q=2l$: the types are $k=1$, $k=3$, $k=6$ (other numbers $0$) and, for $l=1$, $(2,1,2,0),(1,1,1,1),(0,1,0,2)$. If the last three occur $y_0,y_1,y_2$ times, the numbers of $x$, $z$, $P$ give $y_0+y_1+y_2=2y_0+y_1=y_1+2y_2=n$; so $y_0=y_2$, and the number of $a$ is $\ge3+2y_0+y_1=3+n$. Contradiction. So there is a vertex with $g<0$. By (3.8) $\beta|g|$ is a positive multiple of $\frac12$,
and $\beta\le\frac14$, so $|g|\ge2$. *Half vertex:* $P+1>3$, $P<3$, so $q=0$ and $m=|g|+2l\ge2$; $m=2$ gives $l=0$, $k=2\beta$, impossible; $m\ge3$ is impossible because $3z\ge\frac{15}4$. *Full vertex:* $q\ge3$ is impossible. $q=2$: the other angles have the sum $1+2\beta<2$; they are $x$ alone ($g=0$), or $z$ alone and $\beta=\frac16$. $q=1$: the others have the sum $\frac72+\beta$, and $m\ge1+2l$; $l\ge1$ would need
$3z+x=\frac{11}2-\beta>\frac72+\beta$; so $l=0$ and $k=\frac72+\beta-m(\frac32-\beta)$: $m=1$: $k=2+2\beta$, no; $m=2$: $k=\frac12+3\beta$, $\beta=\frac16$; $m=3$: $k=4\beta-1$, $\beta=\frac14$. $q=0$: $m\ge2+2l$; $l\ge1$ would need $4z+x=7-2\beta>6$; so $l=0$, $k=6-m(\frac32-\beta)$: $m=2$: $k=3+2\beta$, no; $m=3$: $\beta=\frac16$; $m=4$: $\beta=\frac14$; $m\ge5$: $5z\ge\frac{25}4>6$. So $\beta=\frac14$, which is $\{60,75,90,135\}$, or $\beta=\frac16$, in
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

**Step 2: at most $24$ pieces meet at a corner of $\Delta$.** Suppose that more than $24$ pieces meet there. Then some angle is $<\frac1{24}$. The angles are affine functions of $t$; their values at the ends of the parameter intervals are $0$ or $\ge\frac1{24}$ (in fact $\ge\frac12$; checked by the program). So this angle tends to $0$ at one end. Let $s$ be the smallest of the angles that vanish at this end; $s<\frac1{24}$, and the
angles are $\alpha_j=A_j+B_js$ with $\sum B_j=0$. The program prints the eight cases that occur and checks: if $A_j=0$, then $B_j\ge1$; if $A_j>0$, then $A_j\ge\frac32$, $4A_j\in\mathbb Z$, $|B_j|\le\frac32$. For a type $m$ with $m\cdot\alpha=\tau$ we have $m\cdot A+s\,m\cdot B=\tau$. If $m\cdot A>\tau$, then $m\cdot A-\tau\ge\frac14$ and $m\cdot B\le-\frac1{4s}<-6$; but at a vertex there are
at most four angles with $A_j\ne0$, because these angles are $\ge\frac32-\frac1{16}>\frac65$, so $m\cdot B\ge-4\cdot\frac32=-6$. Hence $m\cdot A\le\tau$ and $m\cdot B\ge0$ for all types. At a corner vertex $m\cdot A=0$, since the angles with $A_j\ne0$ are $>1$, and so $m\cdot B=1/s>0$. This contradicts (3.1) with $w=B$.

**Step 3.** At a corner vertex at most two different corners of $Q$ occur (three angles $\le1$ would leave $\ge6$ for the other two). For each family the program solves the equation $m\cdot\alpha(t)=1$ for all $m$ with at most two non-zero entries and $\sum m_j\le40$. This gives $365$ different sets of angles. For each of them it computes all half, full and corner types and looks for a rational vector $w$ with $w\cdot m\ge0$ for all half and
full types, $w\cdot m\ge1$ for all corner types and $\sum w_j\le0$, and verifies these inequalities exactly. Such a vector contradicts (1.1), because $\sum_vw\cdot m(v)=n\sum w_j$. It is found for all sets except $\{30,90,120,135,165\}$, $\{60,90,105,135,150\}$ and four sets that contain $60$ and $120$ and belong to $\mathcal F_5$. $\square$

Lemma 1.1 and Propositions 3.1–3.3 prove Claim 2. (As a test, all sets of angles that are multiples of $180/N$ degrees were checked by linear programming for $N\le120$ if $k=4$, $N\le60$ if $k=3$, and for thirteen values $N\le48$ if $k=5$: no other balanced sets were found.)

## 4. The sides of $\Delta$

From now on angles are in degrees again. Let $S$ be a side of $\Delta$ and consider the sides of pieces on $S$ in their order. The first one starts at a corner of $\Delta$, the last one ends at a corner of $\Delta$, and between two consecutive ones there is a half vertex. So only corners of $Q$ that occur at half vertices or at corners of $\Delta$ are end points of sides on $S$.

*(4.1) Corner rule. Suppose that the only corner types are single angles $60$. Then at a corner of $\Delta$ there is one piece with one corner of $60$, and both sides of the piece at this corner lie on $\partial\Delta$. So both neighbours of this corner of $Q$ occur at half vertices.*

(A side that covers $S$ completely would end at another corner of $\Delta$, again at an angle $60$, which also occurs at half vertices in the types $\{60,60,60\}$; this case does not disturb the use below.)

**Lemma 4.1.** The angle sets $\{45,60,105,150\}$, $\{60,75,90,135\}$, $\{60,72,96,132\}$, $\{60,90,105,135,150\}$ do not occur for any $n$. For $\{40,60,100,160\}$ the cyclic order is $(60,40,160,100)$.

*Proof.* In all five cases $60$ occurs once and is the only corner type. The half types are $\{45^4\},\{60^3\}$; $\{60^3\},\{90^2\}$; $\{60^3\}$; $\{60^3\},\{90^2\}$; $\{40^3,60\},\{60^3\},\{40^2,100\}$. By (4.1) both neighbours of $60$ are among $\{45\}$, $\{90\}$, $\emptyset$, $\{90\}$, $\{40,100\}$. $\square$

**Lemma 4.2.** Let $k=4$ with the angles $60,120,\theta,\theta'=180-\theta$, $0<\theta\le90$.
(a) If $\theta\notin\{30,60,80,90\}$, then at every vertex the angles $\theta$ and $\theta'$ occur equally often. If $\theta=80$, this holds at the half vertices.
(b) If $60$ and $120$ are neighbours (so that $Q$ is a trapezoid) and $\theta\notin\{30,60,90\}$, the dissection does not exist, for any $n$.

*Proof.* (a) Suppose that $\theta,\theta'$ occur $x$ and $x'>x$ times at a vertex; the other angles have the sum $60h$. Then $(x'-x)\theta=180x'+60h-\tau$, and $\theta<90$. $\tau=60$: the right side is $\ge120x'$, no. $\tau=180$: $x'\ge2$ is impossible ($\theta'>90$), and $x'=1$, $x=0$ gives $\theta=60h$, so $\theta=60$. $\tau=360$: $x'\le3$. $x'=1$: $\theta=60h-180$, $\theta=60$. $x'=2$: $x=0$: $\theta=30h$, $\theta\in\{30,60\}$; $x=1$:
$\theta=60h$, $\theta=60$. $x'=3$: $x=0$: $\theta=60+20h\in\{60,80\}$; $x=1$: $\theta\ge90$; $x=2$: $\theta\ge180$. So $x'\le x$ at all vertices if $\theta\notin\{30,60,80,90\}$, and at all half vertices if $\theta=80$. In the first case (3.1) gives $x=x'$. For $\theta=80$ the half types are $\{80,100\}$, $\{60,60,60\}$, $\{60,120\}$.
(b) The sides of $Q$ have the end angles $(60,120)$, $(120,\theta_1)$, $(\theta_1,\theta_2)$, $(\theta_2,60)$ with $\{\theta_1,\theta_2\}=\{\theta,\theta'\}$. On $S$ the ends $\theta_1$ and $\theta_2$ occur equally often by (a), because every half vertex with such an angle on $S$ is $\{\theta,\theta'\}$. (By (a) this is clear for a half vertex on $S$: $60\cdot$(number)$+180x=180$.) (A corner of $\Delta$ contains no $\theta$, for the same reason.) So the
sides $(120,\theta_1)$ and $(\theta_2,60)$ occur equally often on $S$, and therefore the ends $60$ and $120$ as well. But $S$ starts and ends with an end $60$, and at the half vertices $\{60,120\}$, $\{60,60,60\}$ there are at least as many ends $60$ as ends $120$. Contradiction. $\square$

**Lemma 4.3.** Let $k=5$. Then the cyclic order of the angles is one of the following:
(P1) $(120,60,60,y,z)$ with $y+z=300$, $120<y,z<180$; (P2) $(60,90,120,150,120)$; (P3) $(60,90,150,120,120)$; (P4) one of the four orders $(a,b,d,e,c)$, $(a,b,e,d,c)$, $(a,b,e,c,d)$, $(a,b,d,c,e)$ of $a,b,c,d,e=30,90,120,135,165$.

*Proof.* By Proposition 3.3 and Lemma 4.1 we have $\mathcal F_5$ or $\{30,90,120,135,165\}$.

*Family $\mathcal F_5$:* $60,120,x\le y\le z$, $x+y+z=360$. As $z<180$, $x+y>180$ and $y,z>90$.

(i) *None of $x,y,z$ is $60$ or $120$.* We claim that $x,y,z$ do not occur at half vertices and at corners of $\Delta$. A half vertex that contains $y$ has the remaining angle $180-y<x$, so it contains only $60,120$ besides $y$, and $y=120$; the same for $z$. So a half vertex or a corner of $\Delta$ can contain only $x$; suppose that this happens. At a half vertex $ix+60h=180$ with $i\ge1$, $h\in\{0,1,2\}$, so $x=\frac{60(3-h)}i$ and, since $x\le120$ and $x\ne60,120$,
$x\in\{\frac{180}i\ (i\ge2,i\neq3),\frac{120}i\ (i\ge3),\frac{60}i\ (i\ge2)\}$; at a corner of $\Delta$, $x=\frac{60}i$, $i\ge2$. In particular $x\le90$. Let $u$ be the number of $y$ and $z$ minus twice the number of $x$ at a vertex. By (3.1) $\sum u=0$, and there is a vertex with $u<0$; so there is a vertex with $u>0$, and it is a full vertex. Let $j,k,i$ be the numbers of $y,z,x$ there; $j+k>2i$, $j+k\le3$; the other angles have the sum $60h$.
$j+k=1$: then $i=0$ and $y$ or $z=360-60h=120$, no. $j+k=2$, $i=0$: $y+z=360-60h$ gives $x=60h$, no; $2y=360-60h$ or $2z=360-60h$ gives $y=150$ or $z=150$. $j+k=3$, $i=1$: $x+y+(\ldots)$: the sum is at least $x+3y>180+2\cdot90$, no. $j+k=3$, $i=0$: $3y=360-60h$ or $3z=360-60h$ gives $y=100$ or $z=100$; $2y+z=360-60h$ gives $y=x-60h\le x\leq90$, no; $y+2z=360-60h$ gives $z=x-60h$, no.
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
the direction of $ab$ gives $|ab|=\frac{\sqrt3}2|cd|+\cos15^\circ|de|+\frac{\sqrt3}2|ea|>|de|$. Contradiction.
*Order $(a,b,c,e,d)$:* now $|ab|=\frac{\sqrt3}2|bc'|+\cos15^\circ|ed|+\frac{\sqrt3}2|da|$ with $|bc'|=|ce|$, and $|da|=2|bc|+|ce|+2\sin15^\circ|ed|$; so $|ab|>(\cos15^\circ+\sqrt3\sin15^\circ)|ed|>|ed|$. The sides $da$ of $T_1,T_2$ on the bisector end at a vertex of type $\{d,d,b\}$ or $\{d,d,a^3\}$. In the first case a piece has its corner $b$ there, and its side $ab$ lies along a side $ed$ of $T_1$ or $T_2$; then $e$ is at a half vertex. In the second case the piece next to $T_1$
has its corner $a$ there, and along the side $ed$ of $T_1$ it has the side $ab$ (impossible, as before) or $da$, and then $|da|=|ed|$, because $d,e$ are not at half vertices. The same holds next to $T_2$. So the middle one of the three pieces lies between two sides $ab$, and its side $da$ lies along one of them; as $d$ is not at a half vertex, $|da|\ge|ab|>|ed|$. Contradiction.
The remaining orders, up to reflection, are those in (P4). $\square$

